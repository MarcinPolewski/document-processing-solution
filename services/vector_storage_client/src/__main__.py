from __future__ import annotations
from typing import TYPE_CHECKING

from fastapi.responses import JSONResponse
from auth.errors import MissingAuthenticatedUserError
from auth.jwt_validation_servcie import JwtValidationService
from auth.authorization_context import AuthorizationContext
from dependency_injector.wiring import inject,Provide
import sys
from pathlib import Path
from auth.token_middleware import JwtTokenMiddleware
from container import Container
from fastapi import FastAPI
from core.api.router import router
import uvicorn
from fastapi import status
import logging 

if TYPE_CHECKING:
    from fastapi import Request
    from app_config import AppConfig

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
    jwt_validation_service:JwtValidationService = Provide[Container.jwt_validation_service],
    authorization_context: AuthorizationContext = Provide[Container.authorization_context]
    ) -> FastAPI:

    app = FastAPI()
    app.include_router(router)
    
    # Add middleware - note that app is passed as first parameter
    app.add_middleware(
        JwtTokenMiddleware, 
        jwt_token_service=jwt_validation_service, 
        authorization_context=authorization_context
    )

    app.exception_handler(MissingAuthenticatedUserError)
    async def handle_missing_user_exception(request: Request, exc:MissingAuthenticatedUserError):
        logger.error(f"Missing authenticated user: {exc}")
        return JSONResponse(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, content={"detail": "Internal Server Error"})

    return app

@inject 
def run_app(app: FastAPI, app_config: AppConfig = Provide[Container.app_config]):
    uvicorn.run(app, host=app_config.host, port=app_config.port)

def run_orm_mappers():
    from core.infrastructure.database.sql_alchemy_database import run_mappers as run_core_mappers

    run_core_mappers()
    logger.info("ORM mappers initialized successfully.")

def main():
    run_orm_mappers()  # Run mappers FIRST
    wire_dependencies()
    app: FastAPI = setup_app()
    run_app(app)


if __name__ == '__main__':
    main()
