from datetime import datetime
from pydantic import BaseModel
from fastapi import UploadFile

class FindChunksRequest(BaseModel): 
    text_query: str
    limit: int = 5
    offset: int = 0 

class ChunkDTO(BaseModel):
    file_id: str
    text_content: str
    metadata: dict 
    created_at: datetime 
    updated_at: datetime


class FindChunksResponse(BaseModel): 
    chunks: list[ChunkDTO]
    limit: int 
    offset: int