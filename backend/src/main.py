from fastapi import Depends, FastAPI
from sqlmodel import SQLModel

from .api.security import get_current_user
from .api import tasks
from .db import engine


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


app = FastAPI()


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(tasks.router)


@app.get("/users/me")
async def read_users_me(current_user: dict = Depends(get_current_user)):
    return current_user
