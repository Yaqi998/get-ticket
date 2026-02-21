import enum
from datetime import date

from sqlalchemy import Enum, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from get_ticket.database import Base


class BookingMode(str, enum.Enum):
    flexible_single = "flexible_single"
    all_dates = "all_dates"


class Booking(Base):
    __tablename__ = "bookings"

    booking_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    event_id: Mapped[int] = mapped_column(ForeignKey("events.event_id"))
    booking_date: Mapped[date]
    success: Mapped[bool | None] = mapped_column(nullable=True, default=None)
    booking_mode: Mapped[BookingMode] = mapped_column(
        Enum(BookingMode, native_enum=False, length=20),
        default=BookingMode.flexible_single,
    )
    group_id: Mapped[str] = mapped_column(String(36), index=True)

    user = relationship("User", back_populates="bookings")
    event = relationship("Event", back_populates="bookings")
