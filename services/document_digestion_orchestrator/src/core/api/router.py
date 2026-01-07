from __future__ import annotations
from core.domain.chunk import Chunk
from docling_core.types.io import BytesIO
from fastapi.datastructures import UploadFile
from typing import TYPE_CHECKING

from fastapi.exceptions import HTTPException
from fastapi import APIRouter, Depends, status
from dependency_injector.wiring import inject, Provide
from container import Container

if TYPE_CHECKING:
    from core.service_layer.digestion_service import DigestionService
    from core.api.models import FindChunksRequest, FindChunksResponse

router = APIRouter(tags=["document-ingestion"])


@router.post("/find-chunks")
@inject
async def find_chunk(
    find_chunk_request: FindChunksRequest,
    service: DigestionService = Depends(Provide[Container.digestion_service])
) ->FindChunksResponse:
    chunks: list[Chunk] = await service.get_chunks(**find_chunk_request.model_dump())
    return FindChunksResponse(
        chunks=[chunk.chunk_text for chunk in chunks],
        limit=find_chunk_request.limit,
        offset=find_chunk_request.offset

    )
    


