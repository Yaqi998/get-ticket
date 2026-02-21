from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from get_ticket.crud.event import create_event, delete_event, get_event_by_id, get_events_for_user
from get_ticket.dependencies import get_current_user, get_db
from get_ticket.models.user import User
from get_ticket.schemas.event import EventCreate, EventRead

router = APIRouter(prefix="/api/events", tags=["events"])


@router.post("/", response_model=EventRead)
async def add_event(
    data: EventCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await create_event(db, data, user.id)


@router.get("/", response_model=list[EventRead])
async def list_events(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await get_events_for_user(db, user.id)


@router.delete("/{event_id}")
async def remove_event(
    event_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    event = await get_event_by_id(db, event_id)
    if not event or event.user_id != user.id:
        raise HTTPException(status_code=404, detail="Event not found")
    await delete_event(db, event)
    return {"message": "Event deleted"}
