from abc import ABC, abstractmethod
from datetime import datetime


class EventInfo:
    def __init__(
        self,
        event_website: str,
        event_start_time: datetime,
        booking_start_time: datetime,
    ):
        self.event_website = event_website
        self.event_start_time = event_start_time
        self.booking_start_time = booking_start_time


class BaseCrawler(ABC):
    @abstractmethod
    async def fetch_events(self, url: str) -> list[EventInfo]:
        """Crawl a website and return discovered event info."""
        ...
