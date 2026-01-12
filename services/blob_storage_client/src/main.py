import uvicorn
from fastapi import FastAPI
from api import upload_router, fetch_router

app = FastAPI()
app.include_router(upload_router)
app.include_router(fetch_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)