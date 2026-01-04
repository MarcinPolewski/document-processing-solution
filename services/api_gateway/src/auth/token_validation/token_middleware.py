from __future__ import annotations
from auth.token_validation.authorization_context import AuthorizationContext
from auth.token_validation.errors import MissingJwtTokenError
from fastapi.exceptions import HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from typing import TYPE_CHECKING
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from fastapi import status
from fastapi import Response

if TYPE_CHECKING:
    from fastapi import Request
    from auth.token_validation.jwt_validation_servcie import JwtValidationService
    from auth.token_validation.models import AuthenticatedUser

class JwtTokenMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, jwt_token_service: JwtValidationService, authorization_context: AuthorizationContext, excluded_paths: list[str] = []):
        super().__init__(app)
        self._jwt_token_service = jwt_token_service
        self._authorization_context = authorization_context
        self._excluded_paths = excluded_paths

    def is_path_excluded(self, path: str) -> bool:
        for excluded_path in self._excluded_paths:
            if path.startswith(excluded_path.rstrip("*")):
                return True
        return False

    async def dispatch(self, request: Request, call_next) -> Response:
        if self.is_path_excluded(request.url.path):
            response = await call_next(request)
            return response
            
        authorization_header = request.headers.get("Authorization")
        if not authorization_header or not authorization_header.startswith("Bearer "):
            return Response(status_code=status.HTTP_401_UNAUTHORIZED, content="Unauthorized. Missing JWT token")        
        jwt_token = authorization_header.replace("Bearer ", "", 1)
        
        try:
            authenticated_user: AuthenticatedUser  = self._jwt_token_service.get_user_from_token_with_validation(jwt_token)
            with self._authorization_context.with_user(authenticated_user):
                response = await call_next(request)
                return response
        except MissingJwtTokenError as e:
            return Response(status_code=status.HTTP_401_UNAUTHORIZED, content="Unauthorized. Missing JWT token")
        except InvalidTokenError as e:
            return Response(status_code=status.HTTP_401_UNAUTHORIZED, content="Unauthorized. Invalid token received")
