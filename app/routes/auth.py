from fastapi import APIRouter,status,HTTPException
from uuid import uuid4
from app.schemas.auth import (UserRegister,UserLogin,UserResponse,TokenResponse)
from app.core.security import (hash_password,verify_password,create_access_token,create_refresh_token)

router = APIRouter(
    prefix='/auth',
    tags=['Authentication']
)

users = []

@router.get('/')
def get_auth():
    return{
        "message":'User fetch successfully',
        "users": users
    }

@router.post('/register', response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def register_user(user: UserRegister):
    email = user.email.strip().lower()

    for exist_user in users:
        if exist_user['email'] == email:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail='Email already exist'
            )

    hashed_password = hash_password(user.password)

    new_user = {
        "id": str(uuid4()),
        "name": user.name,
        "email": email,
        "password": hashed_password
    }

    users.append(new_user)

    return new_user

@router.post('/login',response_model=TokenResponse)
def login_user(user: UserLogin):
    email = user.email.strip().lower()

    existing_user = None

    for strored_user in users:
        if strored_user['email'] == email:
            existing_user = strored_user
            break

    if not existing_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Invalid email or password'
        )

    if not verify_password(user.password, existing_user['password']):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='Invalid Email or password'
        )

    token_data = {
        'sub': existing_user['id'],
        'email': existing_user['email']
    }

    access_token = create_access_token(token_data)
    refresh_token = create_refresh_token(token_data)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }
