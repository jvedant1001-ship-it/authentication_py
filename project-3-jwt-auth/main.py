from fastapi import FastAPI ,HTTPException , Depends ,status
from fastapi.security import OAuth2PasswordRequestForm
import models
from sqlalchemy import select
from sqlalchemy.orm import Session 
from database import engine , SessionLocal , get_db , Base
from schema import UserCreate , UserResponse ,UserUpdate ,Token 
from dependencies import get_current_user ,oauth2_scheme , OAuth2PasswordBearer 
from config import settings
from auth import hashed_password , verifypassword , create_access_token
from typing import Annotated
from datetime import time,timedelta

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
            detail=' username already exists'
        )
    new_user = models.User(
        username = user.username,
        password = user.password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

oauth2_form = Depends(OAuth2PasswordRequestForm)

@app.post('/login',response_model=Token)
def login(db : DbSession,form_data: OAuth2PasswordRequestForm = oauth2_form):
        user = db.query(models.User).filter(
            models.User.username == form_data.username
        ).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={
                    "WWW-Authenticate": "Bearer"
                }
            )

        if not verifypassword(
            form_data.password,
            user.password
        ):

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={
                    "WWW-Authenticate": "Bearer"
                }
            )

        access_token_expires = timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

        access_token = create_access_token(
            data={"sub": str(user.id)},
            expire_delta=access_token_expires
)

        return {
            "access_token": access_token,
            "token_type": "bearer"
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
