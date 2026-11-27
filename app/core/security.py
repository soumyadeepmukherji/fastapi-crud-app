import jwt

from datetime import datetime, timedelta, timezone
from pwdlib import PasswordHash

SECRET_KEY = "ma3qhmXs9UmyIUl6lrI1xJ-1bcdWAO5tsFYGdNrGgbs"
ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = 5
REFRESH_TOKEN_EXPIRE_DAYS = 7

passwordhash = PasswordHash.recommended()

def hash_password(password: str):
    return passwordhash.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return passwordhash.verify(plain_password,hashed_password)

def create_access_token(data: dict):
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    payload.update({
        'exp': expire,
        'type': 'access'
    })

    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)

def create_refresh_token(data: dict):
    payload = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)

    payload.update({
        'exp': expire,
        'type': 'refresh'
    })

    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)