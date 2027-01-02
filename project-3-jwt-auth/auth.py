from datetime import UTC, datetime, timedelta

import jwt
from config import settings
from pwdlib import PasswordHash

hashed_password = PasswordHash.recommended()

def hashpassword(password:str) -> str:
    return hashed_password.hash(password)

def verifypassword(password:str,hashed_password: str) -> bool:
    return verifypassword(password,hashed_password)

def create_access_token(data : dict , expire_delta:timedelta |None = None):
    to_encode = data.copy()
    if expire_delta:
        expire = datetime.now(UTC) + expire_delta
    
    else:
            expire = datetime.now(UTC) + timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            )

    to_encode.update({
            "exp": expire
        })

    encoded_jwt = jwt.encode(
            to_encode,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM
        )

    return encoded_jwt


def decode_access_token(token: str):

        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
            options={
                "require": ["exp", "sub"]
            }
        )

        user_id = payload.get("sub")

        if not isinstance(user_id, str) or not user_id:
            raise jwt.InvalidTokenError("Invalid subject")

        return user_id
