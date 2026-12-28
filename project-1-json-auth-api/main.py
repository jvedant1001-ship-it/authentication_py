
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from storage import get_next_id, get_username, load_users, save_users

app =FastAPI()

class User(BaseModel):
    
    username: str
    password: str

class UpdateUser(BaseModel):
    username: str | None = None
    password: str | None = None

class AuthUser(BaseModel):
    username: str
    password: str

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
                'user':existing_user['username']
            }

    
@app.put("/users/{user_id}")
def update_user(user_id: int, auth: AuthUser, user: UpdateUser):

    users = load_users()

    for existing_user in users['users']:

        if user_id == existing_user['id']:
            
            if (auth.username != existing_user['username'] or
                auth.password != existing_user['password']):

                raise HTTPException(
                    status_code=401,
                    detail="Authentication failed"
                )

            if user.username is not None:
                if (
                    user.username != existing_user['username']
                    and get_username(user.username)
                ):
                    raise HTTPException(
                        status_code=400,
                        detail="Username already taken"
                    )

                existing_user['username'] = user.username

            if user.password is not None:
                existing_user['password'] = user.password

            save_users(users)

            return {
                "message": "User updated successfully",
                "user": {
                    "id": existing_user['id'],
                    "username": existing_user['username']
                }
            }

    raise HTTPException(
        status_code=404,
        detail="User not found"
    )
       

@app.delete("/users/{user_id}")
def delete_user(user_id: int,user:User):
    users = load_users()
    for existing_user in users['users']:
        if existing_user['id'] == user_id:
            if (user.username != existing_user['username'] or 
                user.password != existing_user['password']):
                raise HTTPException(
                    status_code = 401,
                    detail = " username and password doesn't match"
                )
            users['users'].remove(existing_user)
           
            save_users(users)

            return{
                'msg':'user delted succedfully'
            }
    raise HTTPException(
            status_code = 404,
            detail = ' user id not found'
        )