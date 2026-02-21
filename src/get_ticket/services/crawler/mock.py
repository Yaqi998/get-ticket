from datetime import datetime, timedelta

from get_ticket.services.crawler.base import BaseCrawler, EventInfo


class MockCrawler(BaseCrawler):
    """Stub crawler that returns fake event data for testing."""

    async def fetch_events(self, url: str) -> list[EventInfo]:
        now = datetime.now()
        return [
            EventInfo(
                event_website=url,
                event_start_time=now + timedelta(days=30),
                booking_start_time=now + timedelta(days=7),
            )
        ]
