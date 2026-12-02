from fastapi import FastAPI

from app.database import Base, engine
from app.routers import todos

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="FastAPI CRUD project",
    version="1.0.0"
)

app.include_router(todos.router)


@app.get("/")
async def root():
    return {"message": "Todo API is running!"}
