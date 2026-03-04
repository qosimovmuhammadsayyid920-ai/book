from fastapi import APIRouter, Depends
from schemas import AuthorCreate, AuthorPartialUpdate, AuthorRespons, DeleteRespons
from database import get_db
import crud
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/authors/", response_model=AuthorRespons)
def create_authors(author: AuthorCreate, db: Session = Depends(get_db)):
    return crud.create_author(author, db)

@router.get("/authors/", response_model=AuthorRespons)
def get_author(db: Session = Depends(get_db)):
    return crud.read_author(db)

@router.get("/authors/{authors_id}", response_model=AuthorRespons)
def get_author_info_by_id(author_id: int, db: Session = Depends(get_db)):
    return crud.read_author_by_id(author_id, db)

@router.put("/authors/{author_id}", response_model=AuthorRespons)
def update_authors(author_id: int, author_data: AuthorCreate, db: Session = Depends(get_db)):
    return crud.update_author(author_id, author_data, db)

@router.patch("/authors/{author_id}", response_model=AuthorRespons)
def update_authors_info_only_one(author_id: int, author_data: AuthorPartialUpdate, db: Session = Depends(get_db)):
    return crud.update_one_info_to_author(author_id, author_data, db)

@router.delete("/authors/{author_id}", response_model=DeleteRespons)
def delete_author_info(author_id: int, db: Session = Depends(get_db)):
    return crud.delete_author(author_id, db)
