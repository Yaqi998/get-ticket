from pydantic import BaseModel, EmailStr


class UserCreate(BaseModel):
    username: str
    password: str
    email: EmailStr
    phone_number: str | None = None
    payment_info: str | None = None


class UserRead(BaseModel):
    id: int
    username: str
    email: str
    phone_number: str | None = None

    model_config = {"from_attributes": True}


class UserLogin(BaseModel):
    username: str
    password: str
