from pydantic import BaseModel
from fastapi import UploadFile

class AddChunkRequest(BaseModel):
    file_id: str
    chunk: str
    embedding: list[float]



