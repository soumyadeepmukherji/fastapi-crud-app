from pydantic import BaseModel, Field

class UserRegister(BaseModel):
    name: str = Field(..., min_length=3)
    email: str
    password: str = Field(..., min_length=8)

class UserLogin(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: str
    name: str
    email: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"