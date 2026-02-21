from datetime import date, datetime

from get_ticket.crud.booking import (
    cancel_group_siblings,
    create_bookings,
    get_bookings_for_user,
    get_pending_bookings,
    mark_booking,
)
from get_ticket.crud.event import create_event, get_events_for_user
from get_ticket.crud.user import create_user, get_user_by_username
from get_ticket.models.booking import BookingMode
from get_ticket.schemas.booking import BookingCreate
from get_ticket.schemas.event import EventCreate
from get_ticket.schemas.user import UserCreate


async def _make_user(db):
    return await create_user(db, UserCreate(username="test", password="pass", email="t@t.com"))


async def _make_event(db, user_id):
    return await create_event(
        db,
        EventCreate(
            event_website="https://example.com",
            event_start_time=datetime(2026, 6, 1),
            booking_start_time=datetime(2026, 5, 1),
        ),
        user_id,
    )


async def test_create_and_find_user(db):
    user = await _make_user(db)
    found = await get_user_by_username(db, "test")
    assert found is not None
    assert found.id == user.id


async def test_create_event_crud(db):
    user = await _make_user(db)
    event = await _make_event(db, user.id)
    events = await get_events_for_user(db, user.id)
    assert len(events) == 1
    assert events[0].event_id == event.event_id


async def test_date_expansion(db):
    user = await _make_user(db)
    event = await _make_event(db, user.id)
    bookings = await create_bookings(
        db,
        BookingCreate(
            event_id=event.event_id,
            start_date=date(2026, 5, 10),
            end_date=date(2026, 5, 12),
        ),
        user.id,
    )
    assert len(bookings) == 3
    dates = {b.booking_date for b in bookings}
    assert dates == {date(2026, 5, 10), date(2026, 5, 11), date(2026, 5, 12)}
    assert len({b.group_id for b in bookings}) == 1


async def test_mark_booking_and_cancel_siblings(db):
    user = await _make_user(db)
    event = await _make_event(db, user.id)
    bookings = await create_bookings(
        db,
        BookingCreate(
            event_id=event.event_id,
            start_date=date(2026, 5, 10),
            end_date=date(2026, 5, 12),
            booking_mode=BookingMode.flexible_single,
        ),
        user.id,
    )
    # Mark first booking as success
    await mark_booking(db, bookings[0], True)
    await cancel_group_siblings(db, bookings[0].group_id, bookings[0].booking_id)

    all_bookings = await get_bookings_for_user(db, user.id)
    success_count = sum(1 for b in all_bookings if b.success is True)
    failed_count = sum(1 for b in all_bookings if b.success is False)
    assert success_count == 1
    assert failed_count == 2


async def test_get_pending_bookings(db):
    user = await _make_user(db)
    event = await _make_event(db, user.id)
    await create_bookings(
        db,
        BookingCreate(
            event_id=event.event_id,
            start_date=date(2026, 5, 10),
            end_date=date(2026, 5, 10),
        ),
        user.id,
    )
    pending = await get_pending_bookings(db)
    assert len(pending) == 1
