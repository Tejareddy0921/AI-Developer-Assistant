from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.core.security import create_access_token, hash_password, verify_password
from app.models.user_model import User


def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()


def create_user(
    db: Session,
    name: str,
    age: int,
    email: str,
    role: str,
    password: str,
):
    new_user = User(
        name=name,
        age=age,
        email=email,
        role=role,
        password=hash_password(password),
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


def register(
    db: Session,
    name:str,
    age:int,
    email: str,
    role: str,
    password: str,
):
    if get_user_by_email(db, email):
        raise HTTPException(
            status_code=409,
            detail="this  email already exists.",
        )
    return create_user(db, name, age, email, role, password)


def login(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if not user or not verify_password(password, user.password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return {"access_token": create_access_token(user.id), "token_type": "bearer"}
