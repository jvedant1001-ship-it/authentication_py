from datetime import  datetime, timedelta ,timezone

import jwt
from config import settings
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def hashpassword(password: str) -> str:
    return password_hash.hash(password)

def verifypassword(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)

def create_access_token(
    data: dict,
    expire_delta: timedelta | None = None
):
    to_encode = data.copy()

    if expire_delta is None:
        expire_delta = timedelta(minutes=30)

    expire = datetime.now(timezone.utc) + expire_delta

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
