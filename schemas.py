from pydantic import BaseModel, ConfigDict


class CategoryCreate(BaseModel):
    name: str

class CategoryRespons(CategoryCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class CategoryPartialUpdate(BaseModel):
    name: str | None = None

class AuthorCreate(BaseModel):
    name: str

class AuthorRespons(AuthorCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)
class AuthorPartialUpdate(BaseModel):
    name: str | None = None


class BookCreate(BaseModel):
    name: str
    price: float

class BookRespons(BookCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

class BookPartialUpdate(BaseModel):
    name: str | None = None
    price: float | None = None


class DeleteRespons(BaseModel):
    message: str

