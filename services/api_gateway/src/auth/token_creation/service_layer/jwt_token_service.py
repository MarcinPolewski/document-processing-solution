
from auth.token_creation.domain.user import User
from auth.token_creation.errors import MissingJwtTokenError
from auth.token_creation.domain.models import JwtToken
from auth.token_creation.domain.models import AuthenticatedUser
from auth.token_creation.config import JwtCreationConfig
import os
import jwt
from datetime import datetime, timezone
from typing import Dict, Any, Optional
from datetime import timedelta



class JwtCreationService:
    def __init__(self, jwt_config: JwtCreationConfig):
        self._jwt_config = jwt_config

    def create_token(self, user: User):
        now = datetime.now(tz=timezone.utc)
        payload = {
            "iss": self._jwt_config.issuer,
            "sub": user.id,
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(minutes=self._jwt_config.token_expiration_minutes)).timestamp()),
        }

        jwt_token = jwt.encode(
            payload,
            key=self._jwt_config.private_key,
            algorithm=self._jwt_config.algorithm,
        )

        return jwt_token
