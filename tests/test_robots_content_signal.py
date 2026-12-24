from siteprobe.checks.geo.ai_search import GeoAeoCheck
from siteprobe.crawler.robots import RobotsParser
from siteprobe.models.crawl import CrawlPage


def test_robots_parser_group_reset_and_bot_roles():
    robots_txt = """
User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
User-agent: Claude-SearchBot
Allow: /

Content-Signal: ai-train=no, search=yes, ai-input=yes
"""
    parser = RobotsParser(robots_txt)
    status = parser.get_ai_crawler_status()

    assert status["GPTBot"]["allowed"] is False
    assert status["GPTBot"]["role"] == "training"
    assert status["OAI-SearchBot"]["allowed"] is True
    assert status["OAI-SearchBot"]["role"] == "search_retrieval"
    assert status["Claude-SearchBot"]["allowed"] is True
    assert status["Claude-SearchBot"]["role"] == "search_retrieval"

    signals = parser.get_content_signals()
    assert signals == {"ai-train": "no", "search": "yes", "ai-input": "yes"}


def test_geo_aeo_check_flags_content_signal_search_blocked():
    robots = RobotsParser("User-agent: *\nAllow: /\nContent-Signal: ai-train=no, search=no, ai-input=yes\n")
    page = CrawlPage(
        url="https://example.com/",
        depth=0,
        status_code=200,
        html="<html><body><h1>Hello</h1></body></html>",
    )
    findings = GeoAeoCheck().run(page, [page], {"robots": robots, "has_llms_txt": True})
    ids = [f.id for f in findings]
    assert "geo.content_signal.search_blocked" in ids
    assert "geo.ai_bots.blocked" not in ids
