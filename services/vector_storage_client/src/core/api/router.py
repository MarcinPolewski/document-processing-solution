from __future__ import annotations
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


logger = getLogger(__name__)

router = APIRouter(tags=["document-ingestion"])


@router.post("/upload", status_code=status.HTTP_200_OK)
@inject
async def ingest_document(
    add_chunk_request: AddChunkRequest = Body(...),
    service: ChunkService = Depends(Provide[Container.chunk_service])
) -> None:

    service.add_chunk_as_background_task(**add_chunk_request.model_dump())

 