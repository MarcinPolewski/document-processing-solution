from __future__ import annotations
from fastapi.responses import Response
from starlette.middleware.base import BaseHTTPMiddleware
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fastapi import Request


class CsrfMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, excluded_paths: list[str] = []):
        super().__init__(app)
        self._excluded_paths = excluded_paths

    def _is_path_excluded(self, path: str) -> bool:
        for excluded_path in self._excluded_paths:
            if path.startswith(excluded_path.rstrip("*")):
                return True
        return False

    async def dispatch(self, request: Request, call_next) -> Response:
        if self._is_path_excluded(request.url.path):
            return await call_next(request)

        if request.cookies.get("csrf_token") is None: 
            return Response(status_code=403, content="CSRF token missing")

        csrf_from_cookie = request.cookies.get("csrf_token")
        csrf_from_header = request.headers.get("X-CSRF-Token")

        if csrf_from_cookie != csrf_from_header:
            return Response(status_code=403, content="CSRF token invalid")
        
        return await call_next(request)