from pydantic import BaseModel
from fastapi import UploadFile

# general document objects


class DocumentDTO(BaseModel):
    document_id: str
    document_name: str
    document_type: str | None = None
    original_document_url: str | None = None


class ChunkDTO(BaseModel):
    chunk_id: str
    content: str
    matching_score: float | None = None  # ?? would be nice

    # would be nice
    page: int | None = None
    position: int | None = None


class DocumentWithChunks(BaseModel):
    document_id: str
    document_name: str
    matching_score: float | None = None  # ?? would be nice
    matching_chunks: list[ChunkDTO]


class DocumentInformation(BaseModel):
    document_id: str
    document_name: str
    document_type: str | None = None
    upload_date: str
    number_of_pages: int | None = None
    number_of_chunks: int | None = None
    size: int | None = None  # in bytes
    file_url: str | None = None


# Add document


class AddDocumentRequest(BaseModel):
    document: UploadFile


class AddDocumentResponse(BaseModel):
    document_id: str


# search documents


class SearchRequest(BaseModel):
    document_name: str | None = None
    document_type: str | None = None
    semantic_content: str | None = None


class SearchResponse(BaseModel):
    results: list[DocumentWithChunks]
