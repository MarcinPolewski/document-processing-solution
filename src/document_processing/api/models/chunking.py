from pydantic import BaseModel


class ChunkRequest(BaseModel):
    document_id: str
    chunk_size: int
    overlap_size: int
    text_in_md: str


class ChunkDTO(BaseModel):
    chunk_id: str
    content: str
    start_pos: int
    end_pos: int


class ChunkResponse(BaseModel):
    document_id: str
    chunks: list[ChunkDTO]
