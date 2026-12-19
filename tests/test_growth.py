"""Items 4030, 4031 and 4036: the home page's version lines and its video section."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = (ROOT / "index.html").read_text(encoding="utf-8")
LATEST = json.loads((ROOT / "data" / "core" / "latest.json").read_text(encoding="utf-8"))
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
VIDEO = "https://youtu.be/EeUsfhc4K-0"


def long_date(iso):
    y, m, d = iso.split("-")
    return "%d %s %s" % (int(d), MONTHS[int(m) - 1], y)


def test_every_version_line_names_the_latest_release():
    lines = re.findall(r"Version (\d+\.\d+\.\d+)(?:,| released) ([^:;.<]*\d{4})", INDEX)
    assert len(lines) >= 2, lines
    for version, date in lines:
        assert version == LATEST["version"], (version, date)
        assert date.replace("released ", "").strip() == long_date(LATEST["date"]), (version, date)


class Section(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth, self.inside, self.tags, self.links, self.imgs, self.heading = 0, False, [], [], [], ""
        self._h = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "section" and a.get("id") == "watch":
            self.inside, self.depth = True, 0
        if not self.inside:
            return
        if tag == "section":
            self.depth += 1
        self.tags.append(tag)
        if tag == "a":
            self.links.append(a.get("href", ""))
        if tag == "img":
            self.imgs.append((a, self.links[-1] if self.links else None))
        if tag == "h2":
            self._h = True

    def handle_endtag(self, tag):
        if not self.inside:
            return
        if tag == "h2":
            self._h = False
        if tag == "section":
            self.depth -= 1
            if self.depth == 0:
                self.inside = False

    def handle_data(self, data):
        if self.inside and self._h:
            self.heading += data


def test_the_video_section_links_a_picture_to_the_video_and_embeds_nothing():
    s = Section()
    s.feed(INDEX)
    assert s.heading.strip()
    assert s.imgs, "no picture"
    img, link = s.imgs[0]
    assert img.get("alt") and link == VIDEO
    assert (ROOT / img["src"]).is_file()
    assert VIDEO in s.links
    assert not {"iframe", "script", "embed", "object", "video"} & set(s.tags)


def test_the_hero_slider_shows_every_model_without_a_script():
    hero = INDEX.split('<div class="hero">', 1)[1].split('<section', 1)[0]
    track = hero.split('<div class="track"', 1)[1].split('<div class="snav"', 1)[0]
    figs = re.findall(r'<figure class="slide"[^>]*>(.*?)</figure>', track, re.S)
    assert 4 <= len(figs) <= 8, len(figs)
    srcs = []
    for f in figs:
        m = re.search(r'<img src="([^"]+)" alt="([^"]+)" width="1440" height="900"', f)
        assert m, f[:80]
        src, alt = m.groups()
        assert len(alt) > 40 and (ROOT / src).stat().st_size < 300 * 1024
        assert re.search(r"<figcaption>[^<]{20,}</figcaption>", f)
        srcs.append(src)
    assert srcs[0] == "img/turbofan-isometric-cutaway.jpg" and len(set(srcs)) == len(srcs)
    # the buttons are hidden until the page's own script shows them; nothing is loaded from elsewhere
    assert '<div class="snav" hidden>' in hero
    assert "<script src" not in INDEX


LONG_VIDEOS = {"https://youtu.be/iIZ9WDmc7tY", "https://youtu.be/7j5PApJ2IJc"}
PLAYLIST = re.compile(r"^https://www\.youtube\.com/playlist\?list=PL[\w-]+$")


def test_more_walkthroughs_are_pictures_linking_to_youtube():
    """4036: each further walkthrough is a picture, with alt text and its size, that links to the video."""
    s = Section()
    s.feed(INDEX)
    more = s.imgs[1:]
    assert {link for _, link in more} == LONG_VIDEOS
    for img, link in more:
        assert len(img.get("alt", "")) > 40, img
        assert img.get("width") == "1280" and img.get("height") == "720"
        path = ROOT / img["src"]
        assert path.is_file() and path.stat().st_size < 300 * 1024
    for video in LONG_VIDEOS:
        assert s.links.count(video) == 2, video     # the picture and the title
    assert not {"iframe", "script", "embed", "object", "video"} & set(s.tags)


def test_the_series_links_are_youtube_playlists():
    """4036: one link to each series playlist, nothing else from YouTube's player."""
    s = Section()
    s.feed(INDEX)
    lists = [h for h in s.links if "playlist" in h]
    assert len(lists) == 3 and len(set(lists)) == 3
    assert all(PLAYLIST.match(h) for h in lists), lists
