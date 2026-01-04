from pydantic.networks import EmailStr
from pydantic import SecretStr
from datetime import datetime
from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    id: str
    username: str
    email: EmailStr
    hashed_password: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None 

