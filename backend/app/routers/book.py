# app/routers/book.py
from typing import List

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db_session
from app.models.book import Book
from app.schemas.book import BookCreate, BookResponse
from app.utils.blob import upload_image
from app.auth.auth import get_current_user

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


@router.get("/", response_model=List[BookResponse])
def get_books(db: Session = Depends(get_db_session)):
    return db.query(Book).all()


@router.post("/", response_model=BookResponse)
def create_book(
    title: str,
    author: str,
    price: float,
    stock: int,
    description: str = None,
    category_id: int = None,
    front_image: UploadFile = File(None),
    back_image: UploadFile = File(None),
    db: Session = Depends(get_db_session)
):
    front_url = None
    back_url = None

    if front_image:
        front_url = upload_image(front_image.file.read(), front_image.filename)
    if back_image:
        back_url = upload_image(back_image.file.read(), back_image.filename)

    db_book = Book(
        title=title,
        author=author,
        description=description,
        price=price,
        stock=stock,
        category_id=category_id,
        front_image_url=front_url,
        back_image_url=back_url
    )

    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db_session)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.delete("/{book_id}", response_model=BookResponse)
def delete_book(book_id: int, db: Session = Depends(get_db_session)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()
    return book