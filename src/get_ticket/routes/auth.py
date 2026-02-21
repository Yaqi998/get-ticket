from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession

from get_ticket.crud.user import create_user, get_user_by_username
from get_ticket.dependencies import get_db
from get_ticket.schemas.user import UserCreate, UserLogin, UserRead
from get_ticket.security import verify_password

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=UserRead)
async def register(data: UserCreate, db: AsyncSession = Depends(get_db)):
    existing = await get_user_by_username(db, data.username)
    if existing:
        raise HTTPException(status_code=400, detail="Username already taken")
    user = await create_user(db, data)
    return user


@router.post("/login")
async def login(
    data: UserLogin, request: Request, db: AsyncSession = Depends(get_db)
):
    user = await get_user_by_username(db, data.username)
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    request.session["user_id"] = user.id
    return {"message": "Logged in", "user_id": user.id}


@router.post("/logout")
async def logout(request: Request):
    request.session.clear()
    return {"message": "Logged out"}
