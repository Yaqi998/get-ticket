from datetime import datetime

from pydantic import BaseModel


class EventCreate(BaseModel):
    event_website: str
    event_start_time: datetime
    booking_start_time: datetime


class EventRead(BaseModel):
    event_id: int
    event_website: str
    event_start_time: datetime
    booking_start_time: datetime
    user_id: int

    model_config = {"from_attributes": True}
