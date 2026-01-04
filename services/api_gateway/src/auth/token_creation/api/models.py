from pydantic.networks import EmailStr
from pydantic import BaseModel, Field, SecretStr


class LoginRequest(BaseModel):
    username: SecretStr 
    password: SecretStr 

class LoginResponse(BaseModel):
    message: str

class RegisterRequest(BaseModel):
    username: SecretStr 
    password: SecretStr
    email: EmailStr

class RegisterResponse(BaseModel):
    message: str