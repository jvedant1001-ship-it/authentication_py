import json

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from storage import get_username, load_users, save_users , get_next_id

app =FastAPI()

class User(BaseModel):
    
    username: str
    password: str

class UpdateUser(BaseModel):
    username: str | None = None
    password: str | None = None

@app.get('/')
def home():
    return{
    "message": "Welcome to Authentication API"
}

@app.post("/signup")
def signup(user : User):
    if get_username(user.username):
         raise HTTPException(
        status_code=400,
        detail="Username already taken"
    )

    users = load_users()

    new_user = {
        "id": get_next_id(),
        "username": user.username,
        "password": user.password
    }

    users['users'].append(new_user)
    
    save_users(users)

    return {
        "message": "Signup successful",
        'id':new_user['id']
    }



@app.post("/login")
def login(user:User):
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
    users = load_users()
    result = []
    for existing_user in users['users']:
        result.append(
            {
                'id': existing_user['id'] ,
                'username':existing_user['username']
            }
        )
    return result



@app.get("/users/{user_id}")
def get_user(user_id: int):
    users = load_users()
    for existing_user in users['users']:
        if existing_user['id'] == user_id:
            return{
                'id':existing_user['id'],
                'user':User.username
            }

    

@app.put("/users/{user_id}")
def update_user(user_id: int, User: UpdateUser):
    pass


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    pass