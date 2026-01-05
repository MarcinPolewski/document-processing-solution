from pydantic import BaseModel

class UploadRequest(BaseModel):
    filename: str
    file: bytes

class UploadResponse(BaseModel):
    url: str