import jwt
from pwdlib import PasswordHash

from app.middleware.config import ALGORITHM,SECRET_KEY


password_hash = PasswordHash.recommended()

def hash_password(password : str):
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str):
    return password_hash.verify(password, hashed_password)


def create_access_token(user_id : int):
    payload = {
        "sub": str(user_id)
    }
    
    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token
