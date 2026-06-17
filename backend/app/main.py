from fastapi import FastAPI
from app.routers.book import router as book_router
from app.routers.category import router as category_router

app = FastAPI()

app.include_router(book_router)
app.include_router(category_router)