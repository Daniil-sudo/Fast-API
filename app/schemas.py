from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AdvertisementCreate(BaseModel):
    title: str
    description: Optional[str] = None
    price: int
    author: str


class AdvertisementUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    price: Optional[int]


class AdvertisementResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    price: int
    author: str
    created_at: datetime

    class Config:
        orm_mode = True