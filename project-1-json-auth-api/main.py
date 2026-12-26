import json

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from storage import get_username, load_users, save_users

app =FastAPI()

class user(BaseModel):
    username: str
    password: str

class updateuser(BaseModel):
    username: str | None = None
    password: str | None = None

@app.get('/')
def home():
    return{
    "message": "Welcome to Authentication API"
}

@app.post("/signup")
def signup():
    if get_username(user.username):
         raise HTTPException(
        status_code=400,
        detail="Username already taken"
    )

    users = load_users()

    users['users'].append(
        {
            'username':user.username,
            'password':user.password
        }
    )
    
    save_users(users)

    return {
        "message": "Signup successful"
    }



@app.post("/login")
def login(user:user):
    users = load_users()
    for existing_user in users['users']:
        if user.username == existing_user['username'] and user.password == existing_user['password']:
            return {'msg':'succesfully login'}
    raise HTTPException(
            status_code=401,
            detail='username and password does not match'
        )




@app.get("/users")
def get_users():
    pass

@app.get("/users/{user_id}")
def get_user(user_id: int):
    pass

@app.put("/users/{user_id}")
def update_user(user_id: int, user: updateuser):
    pass


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    pass