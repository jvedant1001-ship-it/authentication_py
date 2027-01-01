
import pydantic


class UserCreate(pydantic.BaseModel):
    username: str = pydantic.Field(min_length=4, max_length=64)
    password: str = pydantic.Field(min_length=8, max_length=64)


class UserUpdate(pydantic.BaseModel):
    # Both fields are optional during an update
    username: str | None = pydantic.Field(
        default=None,
        min_length=4,
        max_length=64
    )

    password: str | None = pydantic.Field(
        default=None,
        min_length=8,
        max_length=64
    )


class UserResponse(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(from_attributes=True)

    id: int
    username: str
 