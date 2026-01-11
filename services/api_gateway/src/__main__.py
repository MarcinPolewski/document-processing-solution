from __future__ import annotations
from auth.csrf.middleware import CsrfMiddleware
from typing import TYPE_CHECKING

from fastapi.responses import JSONResponse
from auth.token_validation.errors import MissingAuthenticatedUserError
from auth.token_validation.authorization_context import AuthorizationContext
from dependency_injector.wiring import inject, Provide
import sys
from pathlib import Path
from auth.token_validation.token_middleware import JwtTokenMiddleware
from container import Container
from fastapi import FastAPI
from core.api.files import router as files_router
from auth.token_creation.api.router import router as auth_router
import uvicorn
from app_config import AppConfig
from fastapi import status
import logging
from fastapi.middleware.cors import CORSMiddleware

if TYPE_CHECKING:
    from fastapi import Request
    from auth.token_validation.jwt_validation_servcie import JwtValidationService


# Add src directory to Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

logger = logging.getLogger(__name__)


def wire_dependencies():
    from container import inject_dependencies

    inject_dependencies()
    logger.info("Dependencies injected successfully.")


@inject
def setup_app(
    jwt_token_service: JwtValidationService = Provide[Container.jwt_validation_service],
    authorization_context: AuthorizationContext = Provide[Container.authorization_context]
) -> FastAPI:

    app = FastAPI()
    app.include_router(files_router)
    app.include_router(auth_router)
    # app.include_router(file_metadata_router)

    # Add middleware - note that app is passed as first parameter
    app.add_middleware(
        JwtTokenMiddleware,
        jwt_token_service=jwt_token_service,
        authorization_context=authorization_context,
        excluded_paths=["/auth/login", "/auth/register", "/auth/csrf-token", "/docs", "/openapi.json"]
    )

    app.add_middleware(
        CsrfMiddleware,
        excluded_paths=["/auth/csrf-token", "/docs", "/openapi.json"]
    )

    # origins = [
    #     "http://localhost:8080",
    #     "http://localhost:80"
    # ]

    # app.add_middleware(
    #     CORSMiddleware,
    #     allow_origins=origins,
    #     allow_credentials=True,
    #     allow_methods=["*"],
    #     allow_headers=["*"],
    # )

    app.exception_handler(MissingAuthenticatedUserError)

    async def handle_missing_user_exception(request: Request, exc: MissingAuthenticatedUserError):
        logger.error(f"Missing authenticated user: {exc}. Most likely due to missing middleware")
        return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"detail": "Internal Server Error"})

    return app


@inject
def run_app(app: FastAPI, app_config: AppConfig = Provide[Container.app_config]):
    uvicorn.run(app, host=app_config.host, port=app_config.port)


def run_mappers():
    from auth.token_creation.infrastructure.database.sql_alchemy_database import run_mappers as token_creation_run_mappers
    token_creation_run_mappers()


def main():
    run_mappers()  # Configure SQLAlchemy mappers first
    wire_dependencies()
    app: FastAPI = setup_app()
    run_app(app)


if __name__ == '__main__':
    main()
