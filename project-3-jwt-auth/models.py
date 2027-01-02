from database import Base
from sqlalchemy import Column, Integer, String


class User ( Base ):
    __table__ = 'users'
    __table_args__ = {  # noqa: RUF012
        "sqlite_autoincrement": True
    }
    id = Column(
        Integer,primary_key=True
    )
    username = Column(
        String(256),
        unique=True,
        nullable=False,
        index=True
    )
    hashed_password = Column(
        String(256),
        nullable=False,
        index=True
    )