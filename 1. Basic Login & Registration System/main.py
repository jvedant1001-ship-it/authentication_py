from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
app = FastAPI()

@app.get("/")
def home():
    return {"msg" : 'welcome'}

users = {}
user_id_counter =  0


class User(BaseModel):
    username: str
    password: str

@app.post("/signup")
def sign_up(user: User):
    global user_id_counter 
    for existing_user in users.values():
        if existing_user["username"] == user.username:
            raise HTTPException(
                status_code=400,
                detail='already taken'
            )
        users[user_id_counter]={
            'id' : user_id_counter,
            'username' :user.username,
            "password": user.password
            
        }
    user_id_counter += 1

    return {"msg" : 'sign up completed successfully',
            'user':{
                "username": user.username,
                "id": user_id_counter - 1


            }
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