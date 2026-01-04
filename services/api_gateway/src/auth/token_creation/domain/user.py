from dataclasses import dataclass
from pydantic.networks import EmailStr
from pydantic import BaseModel, SecretStr 

@dataclass
class User(BaseModel):
    id: str
    username: str
    email: EmailStr
    hashed_password: SecretStr
    created_at: str | None = None
    updated_at: str | None = None 

