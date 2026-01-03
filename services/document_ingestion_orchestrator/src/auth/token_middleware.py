from __future__ import annotations
from auth.authorization_context import AuthorizationContext
from auth.errors import MissingJwtTokenError
from fastapi.exceptions import HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from typing import TYPE_CHECKING
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from fastapi import status

if TYPE_CHECKING:
    from fastapi import Request, Response
    from auth.jwt_token_servcie import JWTTokenService
    from auth.models import AuthenticatedUser

class JwtTokenMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, jwt_token_service: JWTTokenService, authorization_context: AuthorizationContext):
        super().__init__(app)
        self._jwt_token_service = jwt_token_service
        self._authorization_context = authorization_context

    async def dispatch(self, request: Request, call_next) -> Response:
        authorization_header = request.headers.get("Authorization")
        if not authorization_header or not authorization_header.startswith("Bearer "):
            raise HTTPException(status_code=401, detail="Unauthorized. Missing or invalid Bearer token.")
        
        jwt_token = authorization_header.replace("Bearer ", "", 1)
        
        try:
            authenticated_user: AuthenticatedUser  = self._jwt_token_service.get_user_from_token_with_validation(jwt_token)
            with self._authorization_context.with_user(authenticated_user):
                response = await call_next(request)
                return response
        except MissingJwtTokenError as e:
            return Response(status_code=status.HTTP_401_UNAUTHORIZED, content="Unauthorized. Missing JWT token")
            # raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Unauthorized. Missing JWT token")
        except InvalidTokenError as e:
            return Response(status_code=status.HTTP_401_UNAUTHORIZED, content="Unauthorized. Invalid token received")
            # raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=f"Unauthorized. Invalid token received")