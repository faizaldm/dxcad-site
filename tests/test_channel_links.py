"""Item 4038: one short address for each place the owner shares the site."""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))
sys.path.insert(0, str(ROOT / "scripts"))

import build_pages  # noqa: E402
import pagecheck  # noqa: E402

FOLDERS = ["yt", "li", "lp"]
SITE = "https://dxcad.designmatix.co.uk/"


def test_the_script_and_the_checks_know_the_same_channel_links():
    assert [f for f, _ in build_pages.CHANNEL_LINKS] == FOLDERS
    for f in FOLDERS:
        assert pagecheck.CHANNEL_RE.match("%s/index.html" % f)
        assert build_pages.CHANNEL_RE.match("%s/index.html" % f)
    assert not pagecheck.CHANNEL_RE.match("docs/index.html")


def test_each_channel_link_is_committed_as_the_script_makes_it():
    made = build_pages.build_channel_links()
    assert sorted(made) == sorted("%s/index.html" % f for f in FOLDERS)
    for rel, text in made.items():
        assert (ROOT / rel).read_text(encoding="utf-8") == text, rel


def test_each_channel_link_sends_the_visitor_home_and_hides_from_search_engines():
    assert pagecheck.channel_files(str(ROOT)) == sorted("%s/index.html" % f for f in FOLDERS)
    for rel in pagecheck.channel_files(str(ROOT)):
        assert pagecheck.check_channel(str(ROOT), rel) == [], rel
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert '<meta http-equiv="refresh" content="0; url=/">' in text
        assert '<link rel="canonical" href="%s">' % SITE in text
        assert '<meta name="robots" content="noindex, follow">' in text
        assert '<a href="/">' in text
        assert "<script" not in text.lower()


def test_channel_links_are_not_pages_of_the_site():
    pages = set(pagecheck.page_files(str(ROOT))) | set(build_pages.page_files(str(ROOT)))
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    search = json.loads((ROOT / "search.json").read_text(encoding="utf-8"))
    urls = {e["url"] for e in (search if isinstance(search, list) else search.get("pages", []))}
    for f in FOLDERS:
        assert "%s/index.html" % f not in pages
        assert "%s%s/" % (SITE, f) not in sitemap
        assert not any(u.strip("/").startswith(f + "/") or u.strip("/") == f for u in urls), f


def test_the_whole_site_still_passes_its_checks():
    assert pagecheck.check_site(str(ROOT)) == []


def make_copy(tmp_path, rel):
    dest = tmp_path / rel
    dest.parent.mkdir(parents=True)
    shutil.copy(ROOT / rel, dest)
    return dest


def test_a_channel_link_that_does_not_refresh_or_is_indexed_fails(tmp_path):
    dest = make_copy(tmp_path, "yt/index.html")
    text = dest.read_text(encoding="utf-8")
    dest.write_text(text.replace('content="noindex, follow"', 'content="index, follow"')
                    .replace('<meta http-equiv="refresh" content="0; url=/">\n', ""), encoding="utf-8")
    problems = pagecheck.check_channel(str(tmp_path), "yt/index.html")
    assert any("noindex" in p for p in problems), problems
    assert any("home page" in p for p in problems), problems


def test_a_channel_link_with_a_script_or_a_wrong_canonical_fails(tmp_path):
    dest = make_copy(tmp_path, "li/index.html")
    text = dest.read_text(encoding="utf-8")
    dest.write_text(text.replace('href="%s"' % SITE, 'href="%sli/"' % SITE)
                    .replace("</body>", "<script>1</script>\n</body>"), encoding="utf-8")
    problems = pagecheck.check_channel(str(tmp_path), "li/index.html")
    assert any("canonical" in p for p in problems), problems
    assert any("script" in p for p in problems), problems


def test_a_channel_link_listed_in_the_sitemap_fails(tmp_path):
    make_copy(tmp_path, "lp/index.html")
    (tmp_path / "robots.txt").write_text("Sitemap: %ssitemap.xml\n" % SITE, encoding="utf-8")
    (tmp_path / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        '  <url><loc>%slp/</loc><lastmod>2026-12-25</lastmod></url>\n</urlset>\n' % SITE,
        encoding="utf-8")
    problems = pagecheck.check_site(str(tmp_path))
    assert ("sitemap.xml", "lists %slp/, which must stay out of it" % SITE) in problems, problems


def test_the_privacy_notice_names_cloudflare_and_every_channel_link():
    text = (ROOT / "privacy.html").read_text(encoding="utf-8")
    assert "runs no analytics" not in text
    assert "<strong>Cloudflare</strong>" in text
    assert "counts of visits per page" in text
    for f in FOLDERS:
        assert "/%s/" % f in text, f
