from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, get_db
from model import Base
from schema import BookCreate, BookUpdate, BookResponse
from service import *

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/books", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return get_all_books(db)


@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    return add_book(db, book)


@app.put("/books/{book_id}", response_model=BookResponse)
def edit_book(book_id: int, book: BookUpdate, db: Session = Depends(get_db)):
    result = update_book(db, book_id, book)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return result


@app.delete("/books/{book_id}")
def remove_book(book_id: int, db: Session = Depends(get_db)):
    result = delete_book(db, book_id)

    if result is False:
        raise HTTPException(
            status_code=404,
            detail="Sách không tồn tại trong hệ thống"
        )

    return {
        "message": f"Đã xóa thành công sách ID {book_id}"
    }