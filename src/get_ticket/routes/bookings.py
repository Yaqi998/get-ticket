from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from get_ticket.crud.booking import create_bookings, delete_bookings_by_group, get_bookings_for_user
from get_ticket.dependencies import get_current_user, get_db
from get_ticket.models.user import User
from get_ticket.schemas.booking import BookingCreate, BookingRead

router = APIRouter(prefix="/api/bookings", tags=["bookings"])


@router.post("/", response_model=list[BookingRead])
async def add_bookings(
    data: BookingCreate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    if data.start_date > data.end_date:
        raise HTTPException(status_code=400, detail="start_date must be <= end_date")
    return await create_bookings(db, data, user.id)


@router.get("/", response_model=list[BookingRead])
async def list_bookings(
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await get_bookings_for_user(db, user.id)


@router.delete("/group/{group_id}")
async def cancel_booking_group(
    group_id: str,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    deleted = await delete_bookings_by_group(db, group_id)
    if deleted == 0:
        raise HTTPException(status_code=404, detail="Booking group not found")
    return {"message": f"Cancelled {deleted} bookings"}
