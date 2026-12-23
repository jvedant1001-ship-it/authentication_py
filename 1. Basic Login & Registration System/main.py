from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
app = FastAPI()

@app.get("/")
def home():
    return {"msg" : 'welcome'}

class User(BaseModel):
    username: str
    password: str

@app.post("/signup")
def sign_up(user: User):
    return {
        "username": user.username,
        "password": user.password
    }

@app.post("/login")
def log_in():
    return {"message": "User lagged in"}


@app.put("/users/{user_id}")
def update_user (user_id):
    return {"message": "User updated"}


@app.get("/signin")
def sign_in():
    pass


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {"message": "User deleted"}