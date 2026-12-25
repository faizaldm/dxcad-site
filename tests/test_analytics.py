"""Item 4038: cookie-free visit statistics, and a privacy notice that matches them."""
import importlib.util
import re
from pathlib import Path

import pytest

import pagecheck

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("build_pages", ROOT / "scripts" / "build_pages.py")
bp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bp)

TOKEN = "0123456789abcdef0123456789abcdef"
PAGE = "<!doctype html>\n<html>\n<body>\n<p>Hi</p>\n</body>\n</html>\n"


def test_the_script_and_the_checks_know_the_same_statistics_script():
    beacon = bp.BEACON % TOKEN
    assert bp.BEACON_RE.search("\n" + beacon) and pagecheck.BEACON_RE.search("\n" + beacon)
    assert 'src="https://static.cloudflareinsights.com/beacon.min.js"' in beacon
    assert 'type="module"' in beacon and TOKEN in beacon


def test_while_there_is_no_token_no_page_loads_the_statistics_script():
    assert bp.ANALYTICS_TOKEN == "" or re.fullmatch(r"[0-9a-f]{32}", bp.ANALYTICS_TOKEN)
    if bp.ANALYTICS_TOKEN:
        pytest.skip("a token is set: the next test holds the pages")
    for rel in pagecheck.page_files(str(ROOT)):
        assert "cloudflareinsights" not in (ROOT / rel).read_text(encoding="utf-8"), rel
    privacy = (ROOT / "privacy.html").read_text(encoding="utf-8")
    assert "runs no analytics or tracking" in privacy
    assert "<strong>Cloudflare</strong>" not in privacy


def test_with_a_token_every_page_carries_the_script_once_and_the_notice_says_so(monkeypatch):
    monkeypatch.setattr(bp, "ANALYTICS_TOKEN", TOKEN)
    files = bp.build_all(str(ROOT))
    pages = [rel for rel in files if rel.endswith(".html") and not bp.VIEW_RE.match(rel)]
    assert "index.html" in pages and "privacy.html" in pages and "404.html" in pages
    for rel in pages:
        text = files[rel]
        assert text.count("cloudflareinsights") == 1, rel
        assert (bp.BEACON % TOKEN) + "\n</body>" in text, rel
    for rel in files:
        if bp.VIEW_RE.match(rel):
            assert b"cloudflareinsights" not in files[rel], rel
    privacy = files["privacy.html"]
    assert "runs no analytics" not in privacy
    assert "Cloudflare Web Analytics, which counts visits without cookies" in privacy
    assert "<strong>Cloudflare</strong> (Cloudflare, Inc. and its group) counts visits" in privacy
    assert "and counting visits to this website's pages" in privacy
    assert "We keep no access log of this site ourselves." in privacy


def test_the_script_is_added_once_before_the_end_of_the_body_and_taken_away_without_a_token():
    on = bp.with_analytics(PAGE, TOKEN)
    assert on.count("cloudflareinsights") == 1
    assert on.index("cloudflareinsights") < on.index("</body>")
    assert bp.with_analytics(on, TOKEN) == on
    assert bp.with_analytics(on, "") == PAGE
    with pytest.raises(SystemExit):
        bp.with_analytics("<p>no body</p>", TOKEN)


def test_the_notice_blocks_follow_the_token_and_all_must_be_there():
    text = (ROOT / "privacy.html").read_text(encoding="utf-8")
    on = bp.privacy_with_analytics(text, True)
    off = bp.privacy_with_analytics(on, False)
    assert bp.privacy_with_analytics(text, False) == off
    assert "<strong>Cloudflare</strong>" in on and "<strong>Cloudflare</strong>" not in off
    assert "GitHub</strong> hosts this website" in on and "GitHub</strong> hosts this website" in off
    broken = text.replace("<!-- /analytics:interests -->", "")
    with pytest.raises(SystemExit):
        bp.privacy_with_analytics(broken, True)


def test_the_tests_read_pages_without_the_script():
    page = bp.with_analytics(PAGE, TOKEN)
    assert pagecheck.without_beacon(page) == PAGE
