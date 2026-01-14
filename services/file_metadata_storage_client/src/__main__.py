from __future__ import annotations
from typing import TYPE_CHECKING

import sys
from pathlib import Path
import logging

from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from dependency_injector.wiring import inject, Provide
import uvicorn

from auth.errors import MissingAuthenticatedUserError
from auth.jwt_validation_servcie import JwtValidationService
from auth.authorization_context import AuthorizationContext
from auth.token_middleware import JwtTokenMiddleware

from container import Container
from core.api.router import router

if TYPE_CHECKING:
    from fastapi import Request
    from app_config import AppConfig

# Add src directory to Python path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

logger = logging.getLogger(__name__)


# -------------------------
# Dependency Injection
# -------------------------
def wire_dependencies() -> None:
    from container import inject_dependencies

    inject_dependencies()
    logger.info("Dependencies injected successfully.")


# -------------------------
# FastAPI app
# -------------------------
@inject
def setup_app(
    jwt_validation_service: JwtValidationService = Provide[Container.jwt_validation_service],
    authorization_context: AuthorizationContext = Provide[Container.authorization_context]
) -> FastAPI:
    app = FastAPI()

    app.include_router(router)

    # JWT middleware
    app.add_middleware(
        JwtTokenMiddleware,
        jwt_token_service=jwt_validation_service,
        authorization_context=authorization_context,
    )

    # Domain-specific error
    @app.exception_handler(MissingAuthenticatedUserError)
    async def handle_missing_user_exception(
        request: Request,
        exc: MissingAuthenticatedUserError,
    ):
        logger.warning(f"Missing authenticated user: {exc}")
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Authentication required"},
        )

    # Fallback error
    @app.exception_handler(Exception)
    async def handle_general_exception(request: Request, exc: Exception):
        logger.exception("Unhandled exception")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Internal Server Error"},
        )

    return app


# -------------------------
# Run server
# -------------------------
@inject
def run_app(
    app: FastAPI,
    app_config: AppConfig = Provide[Container.app_config],
):
    uvicorn.run(
        app,
        host=app_config.host,
        port=app_config.port,
    )


# -------------------------
# Main
# -------------------------
def main():
    wire_dependencies()
    app: FastAPI = setup_app()
    run_app(app)


if __name__ == "__main__":
    main()
