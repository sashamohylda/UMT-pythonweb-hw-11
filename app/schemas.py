from datetime import date
from pydantic import BaseModel, EmailStr


# --- User Schemas ---

class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    email: EmailStr
    is_verified: bool
    avatar_url: str | None = None

    model_config = {"from_attributes": True}


class UserLogin(BaseModel):
    email: EmailStr
    password: str


# --- Token Schemas ---

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# --- Contact Schemas ---

class ContactCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    birthday: date | None = None
    extra_info: str | None = None


class ContactUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    phone: str | None = None
    birthday: date | None = None
    extra_info: str | None = None


class ContactResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    birthday: date | None = None
    extra_info: str | None = None

    model_config = {"from_attributes": True}
