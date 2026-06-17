# routers/books.py

from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.book import Book
from app.schemas.book import BookCreate, BookResponse
from app.auth.auth import get_current_user
from app.models.user import User

router = APIRouter(
    prefix="/books",
    tags=["Books"],
    dependencies=[Depends(get_current_user)]  # ← all book routes require login
)

@router.get("/", response_model=List[BookResponse])
def get_books(db: Session = Depends(get_db)):

    books = db.query(Book).all()

    return books

@router.post("/", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):

    db_book = Book(
        title=book.title,
        author=book.author,
        description=book.description,
        price=book.price,
        stock=book.stock,
        category_id=book.category_id
    )

    db.add(db_book)
    db.commit()
    db.refresh(db_book)

    return db_book