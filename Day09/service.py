from sqlalchemy.orm import Session
from model import Book
from schema import BookCreate, BookUpdate


def get_all_books(db: Session):
    return db.query(Book).all()


def add_book(db: Session, book: BookCreate):
    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def update_book(db: Session, book_id: int, book_in: BookUpdate):
    db_book = db.query(Book).filter(Book.id == book_id).first()

    if db_book is None:
        return None

    data = book_in.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(db_book, key, value)

    db.commit()
    db.refresh(db_book)

    return db_book


def delete_book(db: Session, book_id: int):
    db_book = db.query(Book).filter(Book.id == book_id).first()

    if db_book is None:
        return False

    db.delete(db_book)
    db.commit()

    return True