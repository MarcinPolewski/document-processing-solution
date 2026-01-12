from pydantic import BaseModel

class FetchRequest(BaseModel):
    filename: str

class FetchResponse(BaseModel):
    file: bytes