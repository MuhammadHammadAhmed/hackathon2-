from fastapi import Depends, FastAPI

from .api.security import get_current_user

app = FastAPI()


@app.get("/users/me")
async def read_users_me(current_user: dict = Depends(get_current_user)):
    return current_user
