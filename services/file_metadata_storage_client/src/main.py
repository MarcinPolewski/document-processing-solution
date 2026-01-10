from fastapi import FastAPI
import logging
import uvicorn

from api.router import router

logger = logging.getLogger(__name__)


def setup_app() -> FastAPI:
    app = FastAPI(title="File Metadata Storage Service")

    app.include_router(router)

    @app.exception_handler(Exception)
    async def generic_exception_handler(request, exc):
        logger.error(f"Unexpected error: {exc}")
        from fastapi.responses import JSONResponse
        from fastapi import status
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "Internal Server Error"},
        )

    return app


app = setup_app()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
