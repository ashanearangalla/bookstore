# app/schemas/book.py
from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str
    description: str | None = None
    price: float
    stock: int
    category_id: int | None = None
    front_image_url: str | None = None
    back_image_url: str | None = None


class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    description: str | None = None
    price: float
    stock: int
    category_id: int | None = None
    front_image_url: str | None = None
    back_image_url: str | None = None

    class Config:
        from_attributes = True