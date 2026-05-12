from fastapi import FastAPI
from pydantic import BaseModel
from auth import signup_user, login_user
from chat import router as chat_router
from documents import router as documents_router

app = FastAPI()


class UserAuth(BaseModel):
    email: str
    password: str


@app.get("/")
def home():
    return {"message": "Backend running"}


@app.post("/signup")
def signup(user: UserAuth):

    return signup_user(
        user.email,
        user.password
    )


@app.post("/login")
def login(user: UserAuth):

    return login_user(
        user.email,
        user.password
    )


app.include_router(chat_router)
app.include_router(documents_router)