from pwdlib import PasswordHash
from datetime import datetime,timedelta,UTC
from jose import jwt
from app.core.config import settings



passwordHash=PasswordHash.recommended()

def hash_password(password:str)->str:
    hashed_password=passwordHash.hash(password)
    return hashed_password

def verify_password(password:str,hashed_password:str)->bool:
    return passwordHash.verify(password,hashed_password)


def create_access_token(data: dict):
    payload = data.copy()

    expire = datetime.now(UTC) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload["exp"] = expire

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )