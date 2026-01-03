from auth.errors import MissingJwtTokenError
from auth.models import JwtToken
from auth.models import AuthenticatedUser
from auth.config import JwtConfig
import os
import jwt
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from cryptography.hazmat.primitives import serialization
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError


class JWTTokenService:
    def __init__(self, jwt_config: JwtConfig):
        self._jwt_config = jwt_config
        
    def get_user_from_token_with_validation(self, jwt_token: str) -> AuthenticatedUser:
        parsed_token = self.validate_and_decode(jwt_token)
        return AuthenticatedUser(
            raw_token=jwt_token,
            user_id=parsed_token.sub
        )



    def validate_and_decode(self, jwt_token: str) -> JwtToken:
        """
        performs JWT Token validation. If token is not valid, raises exceptions from 
        PyJWT library.

        Exceptions:
            jwt.ExpiredSignatureError: If the token has expired
            jwt.InvalidTokenError: If the token is otherwise invalid
        """

        if not jwt_token :
            raise MissingJwtTokenError("JWT token is missing")            

        payload = jwt.decode(
            jwt_token,
            key=self._jwt_config.public_key,
            algorithms=[self._jwt_config.algorithm],
            issuer=self._jwt_config.issuer, 
            options={
                "verify_signature": True,
                "verify_exp": True, 
                "verify_iat": True, 
                "verify_iss": True,
            }
        )

        parsed_token = JwtToken(**payload)
        
        return parsed_token
        