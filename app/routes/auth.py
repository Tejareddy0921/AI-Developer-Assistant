from fastapi import Depends, APIRouter, status
from sqlalchemy.orm import Session
from app.models.user_model import UserResponse, create_new_user, login_user
from app.middleware.config import get_db
from app.service.auth import login, register


router = APIRouter(prefix='/auth',tags=['Authentication'])


@router.post('/register', response_model=UserResponse, status_code=201)
def register_user(
    user: create_new_user, 
    db: Session = Depends(get_db)
    ):
    return register(
        db, user.name,
        user.age,
        user.email, 
        user.role,
        user.password
    )

@router.post('/login')
def login_user_route(
    user: login_user, 
    db: Session = Depends(get_db)
    ):
    return login(
        db, user.email, 
        user.password
    
    )
