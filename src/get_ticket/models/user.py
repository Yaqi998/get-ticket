from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from get_ticket.database import Base
from get_ticket.encryption import EncryptedString


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True)
    password: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255))
    phone_number: Mapped[str | None] = mapped_column(String(20), nullable=True)
    payment_info: Mapped[str | None] = mapped_column(EncryptedString(1024), nullable=True)

    events = relationship("Event", back_populates="user", cascade="all, delete-orphan")
    bookings = relationship("Booking", back_populates="user", cascade="all, delete-orphan")
