from pydantic.networks import EmailStr
from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str 

class LoginResponse(BaseModel):
    message: str
    token: str


class RegisterRequest(BaseModel):
    username: str 
    password: str
    email: EmailStr

class RegisterResponse(BaseModel):
    message: str
    token: str