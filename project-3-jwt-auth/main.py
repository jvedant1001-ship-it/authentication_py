from fastapi import FastAPI ,HTTPException , Depends
import models
from sqlalchemy import select
from sqlalchemy.orm import Session 
from database import engine , SessionLocal , get_db , Base
from schema import UserCreate , UserResponse ,UserUpdate ,Token 
from dependencies import get_current_user
from config import Settings
from auth import hashed_password , verifypassword , create_access_token
from typing import Annotated

app = FastAPI(
        title="JWT Authentication API",
        description="FastAPI authentication using JWT tokens",
        version="1.0.0"
)

Base.metadat.create_all(engine)
DbSession = Annotated[Session, Depends(get_db)]


@app.get('/')
def home():
    return {
        'msg' : 'Welcome user !!'
    }

@app.get('/signup')
def signup(user:UserCreate, db : DbSession):
    existing = db.scalar(select(models.User).where(models.User.username == user.username))
    if existing:
        raise HTTPException(
            status_code=401,
            detail='no username found'
        )
    new_user = models.User(
        username = user.username,
        password = user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

@app.post('/login')
def login(user:UserCreate,db : DbSession):
    existing = db.scalar(models.User.where(models.User.username == user.username))
    if not existing or not verifypassword(user.password, existing.hashed_password):
        raise HTTPException(
            status_code=401,
            detail= ' username or password is invalid'
        )
    return{
        'msg' : 'you are logged in !!'
    }

@app.get('/users',response_model=[UserResponse])
def get_all_users( db:DbSession):
    every_user = db.scalars(select(models.User)).all()
    return every_user

@app.get('/user/{user_id}' , response_model=UserResponse)
def get_user(db:DbSession ,user_id :int,user:UserResponse ):
    existing = db.scalar(models.User.where(models.User.id == user_id))
    if not existing:
        raise HTTPException(
            status_code=401,
            detail='does not exists'
        )
    return existing