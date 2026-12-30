from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
     username: str = Field(min_length=4 , max_length=64)
     password: str = Field(min_length=8 , max_length=64)
    

class UserUpdate(BaseModel):
    username: str | None = Field(min_length=8 , max_length=64)
    password: str | None = Field(default=None, min_length=8, max_length=64)
class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id :int
    username : str