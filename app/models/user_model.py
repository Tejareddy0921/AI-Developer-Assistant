from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Integer, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Base class for the application's database models."""


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    role: Mapped[str] = mapped_column(String(50), nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)


class create_new_user(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=0)
    email: str = Field(min_length=3, max_length=255)
    role: str = Field(min_length=1, max_length=50)
    password: str = Field(min_length=8)


class login_user(BaseModel):
    email: str = Field(min_length=3, max_length=255)
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    age: int
    email: str
    role: str

    model_config = ConfigDict(from_attributes=True)
