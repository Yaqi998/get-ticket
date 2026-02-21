from datetime import date, datetime

from get_ticket.models import Booking, BookingMode, Event, User


async def test_create_user(db):
    user = User(username="alice", password="hashed", email="a@b.com")
    db.add(user)
    await db.commit()
    await db.refresh(user)
    assert user.id is not None
    assert user.username == "alice"


async def test_create_event(db):
    user = User(username="bob", password="hashed", email="b@b.com")
    db.add(user)
    await db.commit()
    await db.refresh(user)

    event = Event(
        event_website="https://example.com",
        event_start_time=datetime(2026, 6, 1),
        booking_start_time=datetime(2026, 5, 1),
        user_id=user.id,
    )
    db.add(event)
    await db.commit()
    await db.refresh(event)
    assert event.event_id is not None


async def test_create_booking(db):
    user = User(username="carol", password="hashed", email="c@b.com")
    db.add(user)
    await db.commit()
    await db.refresh(user)

    event = Event(
        event_website="https://example.com",
        event_start_time=datetime(2026, 6, 1),
        booking_start_time=datetime(2026, 5, 1),
        user_id=user.id,
    )
    db.add(event)
    await db.commit()
    await db.refresh(event)

    booking = Booking(
        user_id=user.id,
        event_id=event.event_id,
        booking_date=date(2026, 5, 15),
        booking_mode=BookingMode.flexible_single,
        group_id="test-group",
    )
    db.add(booking)
    await db.commit()
    await db.refresh(booking)
    assert booking.booking_id is not None
    assert booking.success is None
