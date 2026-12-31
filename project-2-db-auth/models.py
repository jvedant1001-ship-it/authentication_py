from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Mapped, mapped_column


class User(Base):

    __tablename__ = 'users'
    id = Column(
        Integer,
        primary_key=True
        )
    
    username = Column(
        String(100),
        unique=True,
        nullable=False
        )
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
