
from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    username: str = Field(min_length=4, max_length=64)
    password: str = Field(min_length=8, max_length=64)


class UserUpdate(BaseModel):
    # Both fields are optional during an update
    username: str | None = Field(
        default=None,
        min_length=4,
        max_length=64
    )

    password: str | None = Field(
        default=None,
        min_length=8,
        max_length=64
    )


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str

 
class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: str