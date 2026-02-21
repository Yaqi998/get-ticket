from unittest.mock import AsyncMock, patch

from get_ticket.services.scheduler import daily_crawl_job


async def test_daily_crawl_job_runs():
    with patch("get_ticket.services.scheduler.crawler") as mock_crawler:
        mock_crawler.fetch_events = AsyncMock(return_value=[])
        await daily_crawl_job()
        mock_crawler.fetch_events.assert_called_once()
