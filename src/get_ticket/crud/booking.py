import uuid
from datetime import date, timedelta

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from get_ticket.models.booking import Booking, BookingMode
from get_ticket.schemas.booking import BookingCreate


def _expand_dates(start: date, end: date) -> list[date]:
    days = (end - start).days + 1
    return [start + timedelta(days=i) for i in range(days)]


async def create_bookings(
    db: AsyncSession, data: BookingCreate, user_id: int
) -> list[Booking]:
    group_id = str(uuid.uuid4())
    dates = _expand_dates(data.start_date, data.end_date)
    bookings = [
        Booking(
            user_id=user_id,
            event_id=data.event_id,
            booking_date=d,
            booking_mode=data.booking_mode,
            group_id=group_id,
        )
        for d in dates
    ]
    db.add_all(bookings)
    await db.commit()
    for b in bookings:
        await db.refresh(b)
    return bookings


async def get_bookings_for_user(db: AsyncSession, user_id: int) -> list[Booking]:
    result = await db.execute(select(Booking).where(Booking.user_id == user_id))
    return list(result.scalars().all())


async def get_pending_bookings(db: AsyncSession) -> list[Booking]:
    result = await db.execute(select(Booking).where(Booking.success.is_(None)))
    return list(result.scalars().all())


async def mark_booking(db: AsyncSession, booking: Booking, success: bool) -> Booking:
    booking.success = success
    await db.commit()
    await db.refresh(booking)
    return booking


async def cancel_group_siblings(
    db: AsyncSession, group_id: str, exclude_booking_id: int
) -> None:
    """Cancel remaining bookings in a flexible_single group after one succeeds."""
    result = await db.execute(
        select(Booking).where(
            Booking.group_id == group_id,
            Booking.booking_id != exclude_booking_id,
            Booking.success.is_(None),
        )
    )
    for b in result.scalars().all():
        b.success = False
    await db.commit()


async def delete_bookings_by_group(db: AsyncSession, group_id: str) -> int:
    result = await db.execute(select(Booking).where(Booking.group_id == group_id))
    bookings = list(result.scalars().all())
    for b in bookings:
        await db.delete(b)
    await db.commit()
    return len(bookings)
