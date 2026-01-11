from __future__ import annotations
from core.api.models import SearchChunksRequest
from docling_core.types.io import BytesIO
from fastapi.datastructures import UploadFile
from typing import TYPE_CHECKING

from fastapi.exceptions import HTTPException
from fastapi import APIRouter, Depends, status, Body
from dependency_injector.wiring import inject, Provide
from container import Container
from logging import getLogger
from core.api.models import AddChunkRequest

if TYPE_CHECKING:
    from core.service_layer.chunk_service import ChunkService

import numpy as np

def _to_jsonable_embedding(x):
    if x is None:
        return None
    if isinstance(x, np.ndarray):
        return x.tolist()
    # pgvector can sometimes return list already
    return list(x)


logger = getLogger(__name__)

router = APIRouter(tags=["document-ingestion"])


@router.post("/upload", status_code=status.HTTP_200_OK)
@inject
async def ingest_document(
    add_chunk_request: AddChunkRequest = Body(...),
    service: ChunkService = Depends(Provide[Container.chunk_service])
) -> None:
    print("UPLOADING FILE TO VECTOR DB")
    service.add_chunk_as_background_task(**add_chunk_request.model_dump())

 
@router.post("/get-chunks-by-embedding")
@inject
async def get_chunks_by_embedding(
    search_request: SearchChunksRequest = Body(...),
    service: ChunkService = Depends(Provide[Container.chunk_service])
) -> list:
    # For now, return properly structured mock data until the service is implemented
    chunks = await service.find_chunks(
        embedding=search_request.embedding,
        limit=search_request.limit,
        offset=search_request.offset
    )

    return [
        {
            "file_id": chunk.file_id,
            "chunk": chunk.chunk_text,
            "embedding": _to_jsonable_embedding(chunk.embedding),
            "metadata": {},
            "created_at": chunk.created_at,
            "updated_at": getattr(chunk, "updated_at", None)
        }
        for chunk in chunks
    ]
   