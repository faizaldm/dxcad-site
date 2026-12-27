"""Item 4039: the pages an advertisement lands on, trial/NAME.html."""
import html
import re
import shutil
import subprocess
import sys
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path

import pytest

import pagecheck

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "build_pages.py"
sys.path.insert(0, str(ROOT / "scripts"))
import build_pages  # noqa: E402

SLUGS = [spec["slug"] for spec in build_pages.TRIAL_PAGES]
ACTION = "https://licence.designmatix.co.uk/v1/updates/subscribe"


def read(path):
    return pagecheck.without_beacon(Path(path).read_bytes().decode("utf-8").replace("\r\n", "\n"))


def copy_site(dest):
    ignore = shutil.ignore_patterns(".git", ".venv", "logs", "__pycache__", ".pytest_cache")
    shutil.copytree(ROOT, dest, ignore=ignore)
    return str(dest)


def run_script(root, *args):
    return subprocess.run([sys.executable, str(SCRIPT), "--root", str(root), *args],
                          capture_output=True, text=True)


def words(text):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", text)).split())


def article(page):
    return page[page.index('<article class="doc">'):page.index("</article>")]


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags, self.links, self.imgs, self.forms, self.inputs = [], [], [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append(tag)
        if tag == "a":
            self.links.append(a)
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "form":
            self.forms.append(a)
        elif tag == "input":
            self.inputs.append(a)


def parsed(slug):
    p = Tags()
    p.feed(article(read(ROOT / "trial" / ("%s.html" % slug))))
    return p


def test_there_is_a_page_for_each_advertisement():
    assert SLUGS == ["brief-to-drawings", "flat-patterns"]


@pytest.mark.parametrize("slug", SLUGS)
def test_the_page_passes_the_site_checks_and_is_in_the_sitemap(slug):
    rel = "trial/%s.html" % slug
    assert pagecheck.check_page(str(ROOT), rel) == []
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    assert "<loc>https://dxcad.designmatix.co.uk/%s</loc>" % rel in sitemap


@pytest.mark.parametrize("slug", SLUGS)
def test_one_button_downloads_the_home_pages_windows_installer(slug):
    home = read(ROOT / "index.html")
    installers = set(re.findall(r'href="([^"]*/releases/download/[^"]*-setup\.exe)"', home))
    assert len(installers) == 1
    p = parsed(slug)
    buttons = [a for a in p.links if a.get("class") == "btn"]
    assert [a["href"] for a in buttons] == list(installers)
    # no other release file: the other builds are one link away, on the download page
    assert [a["href"] for a in p.links if "/releases/download/" in a["href"]] == list(installers)
    assert any(a["href"] == "/download.html" for a in p.links)


@pytest.mark.parametrize("slug", SLUGS)
def test_a_phone_reader_can_post_the_link_to_their_own_inbox(slug):
    p = parsed(slug)
    mail = [a for a in p.links if a["href"].startswith("mailto:")]
    assert len(mail) == 1 and "self" in mail[0]["class"].split()
    to, _, query = mail[0]["href"][len("mailto:"):].partition("?")
    assert to == ""                                     # nobody's address: the reader's own
    fields = urllib.parse.parse_qs(query)
    assert fields["subject"] == ["DX-CAD free trial"]
    assert "https://dxcad.designmatix.co.uk/download.html" in fields["body"][0]
    page = read(ROOT / "trial" / ("%s.html" % slug))
    assert ".cta .self{order:-1}" in page                # first on a narrow screen, by CSS alone


@pytest.mark.parametrize("spec", build_pages.TRIAL_PAGES, ids=SLUGS)
def test_every_sentence_is_the_home_pages_own(spec):
    home = words(read(ROOT / "index.html"))
    page = words(article(read(ROOT / "trial" / ("%s.html" % spec["slug"]))))
    for sentence in [spec["lead"]] + spec["points"]:
        assert sentence in home, sentence
        assert sentence in page, sentence
    trial = re.search(r'<th scope="row">Free trial</th><td>Every install gets ([^<]*?\. No card '
                      r'needed\.)', read(ROOT / "index.html")).group(1)
    assert "Free for " + html.unescape(trial) in page
    assert "you accept the licence agreement" in page
    assert build_pages.HOME_WINDOWS in home and build_pages.HOME_WINDOWS in page
    # no price on the page: the pricing table is the home page's
    assert "&pound;" not in article(read(ROOT / "trial" / ("%s.html" % spec["slug"])))
    assert not re.search(r"[$]|\bGBP\b|per year", page)


@pytest.mark.parametrize("spec", build_pages.TRIAL_PAGES, ids=SLUGS)
def test_the_version_and_the_picture_come_from_the_data_and_the_home_page(spec):
    latest = build_pages.read_latest(str(ROOT))
    page = read(ROOT / "trial" / ("%s.html" % spec["slug"]))
    assert "Version %s, %s." % (latest["version"], build_pages.long_date(latest["when"])) in page
    p = parsed(spec["slug"])
    assert len(p.imgs) == 1
    img = p.imgs[0]
    assert img["src"] == "/" + spec["picture"] and (ROOT / spec["picture"]).is_file()
    alt = re.search(r'<img src="%s" alt="([^"]*)"' % re.escape(spec["picture"]),
                    read(ROOT / "index.html")).group(1)
    assert img["alt"] == html.unescape(alt) and len(img["alt"]) > 20
    assert img.get("width") and img.get("height")
    assert (ROOT / spec["picture"]).stat().st_size < 300 * 1024


@pytest.mark.parametrize("slug", SLUGS)
def test_the_updates_form_is_the_home_pages_and_nothing_is_a_script_or_an_embed(slug):
    p = parsed(slug)
    assert not {"script", "iframe", "embed", "object", "video"} & set(p.tags)
    assert [f.get("action") for f in p.forms] == [ACTION] and p.forms[0].get("method") == "post"
    emails = [i for i in p.inputs if i.get("type") == "email"]
    assert len(emails) == 1 and emails[0].get("name") == "email" and "required" in emails[0]
    traps = [i for i in p.inputs if i.get("name") == "website"]
    assert len(traps) == 1 and traps[0].get("tabindex") == "-1"
    assert any(a["href"] == "/privacy.html#updates" for a in p.links)
    home_form = re.search(r'<form class="updates".*?</form>', read(ROOT / "index.html"), re.S)
    page_form = re.search(r'<form class="updates".*?</form>',
                          read(ROOT / "trial" / ("%s.html" % slug)), re.S)
    assert words(home_form.group(0)) == words(page_form.group(0))


def test_the_video_link_is_the_home_pages():
    home = read(ROOT / "index.html")
    href, label = re.search(r'<a class="btn" href="(https://youtu\.be/[\w-]+)">(Watch on YouTube '
                            r'\([^)<]*\))</a>', home).groups()
    assert '<a href="%s">%s</a>' % (href, label) in read(ROOT / "trial" / "brief-to-drawings.html")
    assert "youtu" not in article(read(ROOT / "trial" / "flat-patterns.html"))


def test_a_moved_installer_link_moves_the_trial_pages(tmp_path):
    root = copy_site(tmp_path / "site")
    home = Path(root, "index.html")
    text = read(home)
    old = re.search(r"/releases/download/(v[\d.]+)/DX-CAD-", text).group(1)
    home.write_bytes(text.replace("/releases/download/%s/" % old,
                                  "/releases/download/v9.9.9/").encode())
    assert run_script(root, "--check").returncode == 1
    assert run_script(root, "--all").returncode == 0
    for slug in SLUGS:
        page = read(Path(root, "trial", "%s.html" % slug))
        assert "/releases/download/v9.9.9/" in page and "/releases/download/%s/DX-CAD-" % old not in page


@pytest.mark.parametrize("gone", [
    build_pages.TRIAL_PAGES[0]["lead"],
    build_pages.TRIAL_PAGES[1]["points"][0],
    build_pages.HOME_WINDOWS,
])
def test_a_home_page_that_no_longer_says_a_quoted_sentence_stops_the_build(tmp_path, gone):
    root = copy_site(tmp_path / "site")
    home = Path(root, "index.html")
    text = home.read_bytes().decode("utf-8")
    assert gone in text
    home.write_bytes(text.replace(gone, "Something else.").encode())
    done = run_script(root, "--all")
    assert done.returncode != 0 and "index.html" in done.stderr
