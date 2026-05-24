from datetime import datetime
from typing import Optional

from fastapi_users import schemas
from pydantic import BaseModel


class UserRead(schemas.BaseUser[int]):
    display_name: Optional[str] = None
    avatar_url: Optional[str] = None
    invite_code: Optional[str] = None
    invite_count: int = 0
    trial_days: int = 7
    created_at: Optional[datetime] = None


class UserCreate(schemas.BaseUserCreate):
    display_name: Optional[str] = None
    invite_code: Optional[str] = None


class UserUpdate(schemas.BaseUserUpdate):
    display_name: Optional[str] = None
    avatar_url: Optional[str] = None
