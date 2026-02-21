from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from get_ticket.models.user import User
from get_ticket.schemas.user import UserCreate
from get_ticket.security import hash_password


async def get_user_by_username(db: AsyncSession, username: str) -> User | None:
    result = await db.execute(select(User).where(User.username == username))
    return result.scalar_one_or_none()


async def get_user_by_id(db: AsyncSession, user_id: int) -> User | None:
    return await db.get(User, user_id)


async def create_user(db: AsyncSession, data: UserCreate) -> User:
    user = User(
        username=data.username,
        password=hash_password(data.password),
        email=data.email,
        phone_number=data.phone_number,
        payment_info=data.payment_info,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user
