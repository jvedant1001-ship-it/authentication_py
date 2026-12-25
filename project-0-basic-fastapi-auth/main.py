from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"msg" : 'welcome'}

users = {}
user_id_counter =  0


class UpdateUser(BaseModel):
    username: str | None = None
    password: str | None = None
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
def log_in(user:User):
        for existing_user in users.values():
            if user.username ==existing_user['username'] and existing_user.password == users['password']:
                return{'message':'logged in successfully','user':user.username}
        raise HTTPException(
                    status_code=401,
                    detail='wrong username or password'
                )
 


@app.put("/users/{user_id}")
def update_user (user_id:int , user: UpdateUser):
    
        if user_id not in users:
            raise HTTPException(
                status_code=404,
                detail='no user found'
            )
        if user.username is not None:
            users[user_id]['username'] = user.username
        if user.password is not None:
            users[user_id]['password'] = user.password
        return {
        "message": "User updated successfully",
        "user": {
            "id": user_id,
            "username": users[user_id]["username"]
        }
    }

@app.delete("/users/{user_id}")
def delete_user(user_id: int , user : User):
         if user_id not in users:
              raise HTTPException(
                   status_code=404,
                   detail= 'no user found'
              )
         if (
        user.username != users[user_id]["username"]
        or user.password != users[user_id]["password"]
    ):
            raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

         del users[user_id]

         return {
        "message": "User deleted successfully"
    }