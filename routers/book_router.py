from fastapi import APIRouter, Depends
from schemas import BookCreate, BookRespons, BookPartialUpdate, DeleteRespons
from database import get_db
import crud
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/books/", response_model=BookRespons)
def add_book(book: BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(book, db)

@router.patch("/books/{book_id}", response_model=BookRespons)
def partial_update_to_book(book_id: int, book_data: BookPartialUpdate, db: Session = Depends(get_db)):
    return crud.update_one_info_book(book_id, book_data, db)

@router.put("/books/{book_id}", response_model=BookRespons)
def update_to_book(book_id: int, book_data: BookCreate, db: Session = Depends(get_db)):
    return crud.upadte_book(book_id, book_data, db)

@router.get("/books/", response_model=list[BookRespons])
def get_book_info(db: Session = Depends(get_db)):
    return crud.read_book(db)

@router.get("/books/{book_id}", response_model=BookRespons)
def get_book_info_by_id(book_id: int, db: Session = Depends(get_db)):
    return crud.read_book_by_id(book_id, db)

@router.delete("/books/{book_id}", response_model=DeleteRespons)
def category_delete(book_id: int, db: Session = Depends(get_db)):
    return crud.delete_book(book_id, db)
