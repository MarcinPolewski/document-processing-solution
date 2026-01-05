from pydantic import BaseModel, Field, validator
from typing import Optional

class AuthenticatedUser(BaseModel):
    raw_token: str
    user_id: str

class JwtToken(BaseModel):
    iss: str = Field(..., description="Token issuer")
    sub: str = Field(..., description="Token subject (usually user ID)")
    aud: Optional[str] = Field(None, description="Token audience")
    exp: int = Field(..., description="Expiration time (Unix timestamp)")
    iat: int = Field(..., description="Issued at time (Unix timestamp)")
    

    @property
    def user_id(self)-> str:
        return self.sub