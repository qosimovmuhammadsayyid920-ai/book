from fastapi import APIRouter, Depends
from schemas import CategoryRespons, CategoryCreate, CategoryPartialUpdate, DeleteRespons
from database import get_db
import crud
from sqlalchemy.orm import Session

router = APIRouter()

@router.post("/categoryies/", response_model=CategoryRespons)
def create_categories(category_data: CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(category_data, db)

@router.put("/categoryies/{category_id}", response_model=CategoryRespons)
def update_categoryies(category_id: int, category_data: CategoryCreate, db: Session = Depends(get_db)):
    return crud.update_category(category_id, category_data, db)

@router.patch("/categoryies/{category_id}", response_model=CategoryRespons)
def update_category_only_one_info(category_id: int, category_data: CategoryPartialUpdate, db: Session = Depends(get_db)):
    return crud.update_category_only_one_info(category_id, category_data, db)

@router.get("/categoryies/", response_model=CategoryRespons)
def get_category_all_info(db: Session = Depends(get_db)):
    return crud.read_category(db)

@router.get("/categoryies/{category_id}", response_model=CategoryRespons)
def get_category_only_one_info(category_id: int, db: Session = Depends(get_db)):
    return crud.read_category_by_id(category_id, db)

@router.delete("/categoryies/{category_id}", response_model=DeleteRespons)
def delete_category_info(category_id: int, db: Session = Depends(get_db)):
    return crud.delete_category(category_id, db)