from pydantic import BaseModel, Field, validator
from typing import Optional

class AuthenticatedUser(BaseModel):
    raw_token: str
    user_id: str
    csrf_token: Optional[str] = None

class JwtToken(BaseModel):
    iss: str = Field(..., description="Token issuer")
    sub: str = Field(..., description="Token subject (usually user ID)")
    aud: str = Field(..., description="Token audience")
    exp: int = Field(..., description="Expiration time (Unix timestamp)")
    iat: int = Field(..., description="Issued at time (Unix timestamp)")
    csrf_token: Optional[str] = Field(None, description="CSRF token for state-changing requests")
    

    @property
    def user_id(self)-> str:
        return self.sub