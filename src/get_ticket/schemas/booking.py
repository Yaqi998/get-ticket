from datetime import date

from pydantic import BaseModel

from get_ticket.models.booking import BookingMode


class BookingCreate(BaseModel):
    event_id: int
    start_date: date
    end_date: date
    booking_mode: BookingMode = BookingMode.flexible_single


class BookingRead(BaseModel):
    booking_id: int
    user_id: int
    event_id: int
    booking_date: date
    success: bool | None
    booking_mode: BookingMode
    group_id: str

    model_config = {"from_attributes": True}
