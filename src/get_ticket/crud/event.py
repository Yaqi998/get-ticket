from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from get_ticket.models.event import Event
from get_ticket.schemas.event import EventCreate


async def create_event(db: AsyncSession, data: EventCreate, user_id: int) -> Event:
    event = Event(**data.model_dump(), user_id=user_id)
    db.add(event)
    await db.commit()
    await db.refresh(event)
    return event


async def get_events_for_user(db: AsyncSession, user_id: int) -> list[Event]:
    result = await db.execute(select(Event).where(Event.user_id == user_id))
    return list(result.scalars().all())


async def get_event_by_id(db: AsyncSession, event_id: int) -> Event | None:
    return await db.get(Event, event_id)


async def delete_event(db: AsyncSession, event: Event) -> None:
    await db.delete(event)
    await db.commit()
