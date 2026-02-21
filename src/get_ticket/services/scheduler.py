import logging
from datetime import datetime

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from get_ticket.crud.booking import cancel_group_siblings, get_pending_bookings, mark_booking
from get_ticket.database import async_session
from get_ticket.models.booking import BookingMode
from get_ticket.services.booking_engine import execute_booking
from get_ticket.services.crawler.mock import MockCrawler
from get_ticket.services.email import send_notification

logger = logging.getLogger(__name__)

scheduler = AsyncIOScheduler()
crawler = MockCrawler()


async def daily_crawl_job() -> None:
    """Crawl for new event data (stub — logs only)."""
    logger.info("Running daily crawl job at %s", datetime.now())
    events = await crawler.fetch_events("https://example.com/events")
    logger.info("Crawled %d events", len(events))


async def process_pending_bookings() -> None:
    """Check pending bookings and attempt to book if booking window is open."""
    async with async_session() as db:
        bookings = await get_pending_bookings(db)
        now = datetime.now()

        for booking in bookings:
            await db.refresh(booking, ["event", "user"])
            if booking.event.booking_start_time > now:
                continue

            success = await execute_booking(
                booking.event.event_website,
                booking.booking_date.isoformat(),
            )
            await mark_booking(db, booking, success)

            if success:
                await send_notification(
                    booking.user.email,
                    "Booking Confirmed!",
                    f"Your booking for {booking.booking_date} was successful.",
                )
                if booking.booking_mode == BookingMode.flexible_single:
                    await cancel_group_siblings(db, booking.group_id, booking.booking_id)
            else:
                await send_notification(
                    booking.user.email,
                    "Booking Failed",
                    f"Booking attempt for {booking.booking_date} failed. We'll retry.",
                )


def start_scheduler() -> None:
    scheduler.add_job(daily_crawl_job, "cron", hour=6, minute=0, id="daily_crawl")
    scheduler.add_job(
        process_pending_bookings, "interval", minutes=5, id="process_bookings"
    )
    scheduler.start()
    logger.info("Scheduler started")


def stop_scheduler() -> None:
    scheduler.shutdown(wait=False)
    logger.info("Scheduler stopped")
