from fastapi import FastAPI
import uvicorn

from database import Base, engine

from routers.author_router import router as author_router
from routers.book_router import router as book_router
from routers.category_router import router as category_router


Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(author_router, tags=["Authors"])
app.include_router(book_router, tags=["Books"])
app.include_router(category_router, tags=["Categoryies"])

if __name__=="__main__":
    uvicorn.run("main:app", reload=True)
