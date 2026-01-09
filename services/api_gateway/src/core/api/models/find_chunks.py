from pydantic import BaseModel

class FindChunksRequest(BaseModel):
    text_query: str 
    limit: int 
    offset: int

class FindChunksResponse(BaseModel):
    chunks: list[str]    
    limit:int
    offset: int