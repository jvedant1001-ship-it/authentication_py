from typing import Annotated
import models
from auth import hash_password , verify_password
from database import SessionLocal, engine
from fastapi import Depends, FastAPI, HTTPException
from schema import UserCreate, UserResponse, UserUpdate
from sqlalchemy import select
from sqlalchemy.orm import Session

app = FastAPI()

models.Base.metadata.create_all(bind = engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
DbSession = Annotated[Session, Depends(get_db)]


@app.get('/')
def home():
    return{'msg': 'welcome user'}

@app.post('/sign_up',response_model=UserResponse,status_code=201)
def signup(user:UserCreate,db: DbSession):
    existing = db.scalar(select(models.User).where(models.User.username == user.username))
    if existing:
        raise HTTPException(
            status_code=409,
            detail="username already used"
        )
    new_user = models.User(
        username =user.username,
        hashed_password = hash_password(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@app.post('/login')
def login(user:UserCreate, db:DbSession):
    existing = db.scalar(select(models.User).where(models.User.username == user.username))
    if not existing or not verify_password(user.password , existing.hashed_password):
        raise HTTPException(
                        status_code=401,
                        detail='incorrect username or password'
                    )
    return {"msg":'you are logged in !!'}

@app.get('/users')
def all_users(user:UserResponse, db:DbSession):
    every_users = db.scalars(select(models.User)).all()
    return [every_users]

@app.get('/users/user_id')
def get_user(user:UserResponse,db:DbSession):
    existing = db.scalar(select(models.User).where(models.User.id == user.id))
    if existing:
        return{
            'id':models.User.id,
            'username':existing.username
               } 

@app.put('/userupdate/user_id')
def update_user(user:UserCreate , db:DbSession):
    existing = db.scalar(select(models.User).where(models.User.username == user.username))
    if not existing or not verify_password(user.password , existing.hashed_password):
        raise HTTPException(
                                status_code=401,
                                detail='incorrect username or password'
                            )
    update_user = models.User(
        username = user.username,
        hash_password = user.password
    )
    db.add(update_user)
    db.commit()
    db.refresh(update_user)

