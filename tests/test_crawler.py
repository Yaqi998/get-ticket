from get_ticket.services.crawler.mock import MockCrawler


async def test_mock_crawler_returns_events():
    crawler = MockCrawler()
    events = await crawler.fetch_events("https://example.com")
    assert len(events) == 1
    assert events[0].event_website == "https://example.com"
