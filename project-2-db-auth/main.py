from typing import Annotated

import models
from auth import hash_password, verify_password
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

@app.get('/users', response_model=list[UserResponse])
def all_users(db:DbSession):
    every_users = db.scalars(select(models.User)).all()
    return every_users

@app.get('/users/{user_id}', response_model=UserResponse)
def get_user(user_id: int,db:DbSession):
    existing = db.scalar(select(models.User).where(models.User.id == user_id))
    if not existing:
        raise HTTPException(
            status_code=404,
            detail='User not found'
        )
    return existing  


@app.patch('/users/{user_id}', response_model=UserResponse)
def update_user(user_id: int, auth: UserCreate, changes: UserUpdate, db: DbSession):
    existing = db.get(models.User, user_id)
    if not existing:
        raise HTTPException(status_code=404, detail='User not found')

    if auth.username != existing.username or not verify_password(auth.password, existing.hashed_password):
        raise HTTPException(status_code=401, detail='incorrect username or password')

    if changes.username is not None:
        # is the new name used by someone else?
        taken = db.scalar(
            select(models.User).where(
                models.User.username == changes.username,
                models.User.id != user_id
            )
        )
        if taken:
            raise HTTPException(status_code=409, detail='username already used')
        existing.username = changes.username

    if changes.password is not None:
        existing.hashed_password = hash_password(changes.password)

    db.commit()
    db.refresh(existing)
    return existing

@app.delete('/user')
def delete_user(user:UserCreate , db:DbSession):
    existing = db.scalar(select(models.User).where(models.User.username == user.username))
    if not existing or not verify_password(user.password , existing.hashed_password):
            raise HTTPException(
                                    status_code=401,
                                    detail='incorrect username or password'
                                )
    db.delete(existing)
    db.commit()
    return {"message": "User deleted successfully"}