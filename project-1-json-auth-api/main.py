import json

from fastapi import FastAPI
from pydantic import BaseModel
from storage import get_username, load_users, save_users

app =FastAPI()

class UpdateUser(BaseModel):
    username: str | None = None
    password: str | None = None

@app.get('/')
def home():
    return{
    "message": "Welcome to Authentication API"
}

@app.post("/signup")
def signup():
    pass

@app.post("/login")
def login():
    pass

@app.get("/users")
def get_users():
    pass

@app.get("/users/{user_id}")
def get_user(user_id: int):
    pass

@app.put("/users/{user_id}")
def update_user(user_id: int, user: UpdateUser):
    pass


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    pass