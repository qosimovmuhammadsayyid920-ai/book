from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import Book, Author, Category
from schemas import (BookPartialUpdate, BookCreate, BookRespons, CategoryCreate, CategoryPartialUpdate, 
                     CategoryRespons, AuthorCreate, AuthorPartialUpdate, AuthorRespons, DeleteRespons) 

# book

def create_book(book: BookCreate, db: Session) -> BookRespons:
    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return BookRespons.model_validate(db_book)

def read_book(db: Session) -> list[BookRespons]:
    db_books = db.query(Book).all()
    return [BookRespons.model_validate(book) for book in db_books]

def read_book_by_id(book_id: int, db: Session) -> BookRespons:
    db_book = db.query(Book).filter(Book.id == book_id).first()

    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return BookRespons.model_validate(db_book)

def upadte_book(book_id: int, book: BookCreate, db: Session) -> BookRespons:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    for attr, value in book.model_dump().items():
        setattr(db_book, attr, value)
    
    db.commit()
    db.refresh(db_book)
    return BookRespons.model_validate(db_book)

def update_one_info_book(book_id: int, book: BookPartialUpdate, db: Session) -> BookRespons:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    update_data = book.model_dump(exclude_unset=True)
    
    for attr, value in update_data.items():
        setattr(db_book, attr, value)

    db.commit()
    db.refresh(db_book)
    return BookRespons.model_validate(db_book)

def delete_book(book_id: int, db: Session) -> DeleteRespons:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    
    db.delete(db_book)
    db.commit()

    return DeleteRespons(message="Book deleted successfully!")

# author

def create_author(author: AuthorCreate, db: Session) -> AuthorRespons:
    db_author = Author(**author.model_dump())
    db.add(db_author)
    db.commit()
    db.refresh(db_author)
    return AuthorRespons.model_validate(db_author)

def read_author(db: Session) -> list[AuthorRespons]:
    db_author = db.query(Author).all()
    return [AuthorRespons.model_validate(author) for author in db_author]

def read_author_by_id(auhtor_id: int, db: Session) -> AuthorRespons:
    db_author = db.query(Author).filter(Author.id == auhtor_id).first()

    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")

    return AuthorRespons.model_validate(db_author)

def update_author(author_id: int, author: AuthorCreate, db: Session) -> AuthorRespons:
    db_author = db.query(Author).filter(Author.id == author_id).first()
    
    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")
    
    for attr, value in author.model_dump().items():
        setattr(db_author, attr, value)

    db.commit()
    db.refresh(db_author)
    return AuthorRespons.model_validate(db_author)

def update_one_info_to_author(author_id: int, author: AuthorPartialUpdate, db: Session) -> AuthorRespons:
    db_author = db.query(Author).filter(Author.id == author_id).first()

    if db_author is None:
        raise HTTPException(status_code=404, detail="Author not found")
    
    update_data = author.model_dump(exclude_unset=True)
    for attr, value in update_data.items():
        setattr(db_author, attr, value)

    db.commit()
    db.refresh(db_author)
    return AuthorRespons.model_validate(db_author)

def delete_author(author_id: int, db: Session) -> DeleteRespons: 
    db_author = db.query(Author).filter(Author.id == author_id).first()
    if db_author is None:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(db_author)
    db.commit()

    return DeleteRespons(message="Author deleted successfully!")

# category

def create_category(category: CategoryCreate, db: Session) -> CategoryRespons:
    db_category = Category(**category.model_dump())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)

    return CategoryRespons.model_validate(db_category)

def read_category(db: Session) -> list[CategoryRespons]:
    db_category = db.query(Category).all()
    return [CategoryRespons.model_validate(cat) for cat in db_category]

def read_category_by_id(category_id: int, db: Session) -> CategoryRespons:
    db_category = db.query(Category).filter(Category.id == category_id).first()

    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    
    return CategoryRespons.model_validate(db_category)

def update_category(category_id: int, category: CategoryCreate, db: Session) -> CategoryRespons:
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    
    for attr, value in category.model_dump().items():
        setattr(db_category, attr, value)

    db.commit()
    db.refresh(db_category)

    return CategoryRespons.model_validate(db_category)

def update_category_only_one_info(category_id: int, category: CategoryPartialUpdate, db: Session) -> CategoryRespons:
    db_category = db.query(Category).filter(Category.id == category_id).first()
    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    
    update_data = category.model_dump(exclude_unset=True)

    for attr, value in update_data.items():
        setattr(db_category, attr, value)

    db.commit()
    db.refresh(db_category)
    return CategoryRespons.model_validate(db_category)

def delete_category(category_id: int, db: Session):
    db_category = db.query(Category).filter(Category.id == category_id).first()

    if db_category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    
    db.delete(db_category)
    db.commit()
    return DeleteRespons(message="Category deleted successfully!")

