
def main():
    from fastapi import FastAPI
    import uvicorn
    from src.api_gateway.api.controllers.documents import router

    app = FastAPI()
    app.include_router(router)

    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
