from __future__ import annotations
from docling_core.types.io import BytesIO
from fastapi.datastructures import UploadFile
from typing import TYPE_CHECKING

from fastapi.exceptions import HTTPException
from fastapi import APIRouter, Depends, status
from dependency_injector.wiring import inject, Provide
from container import Container
from core.api.models import  DocumentDigestionResponse
from logging import getLogger

if TYPE_CHECKING:
    from core.service_layer.ingestion_service import IngestionService

logger = getLogger(__name__)
router = APIRouter(tags=["document-ingestion"])


@router.post("/ingest", status_code=status.HTTP_200_OK, response_model=DocumentDigestionResponse)
@inject
async def ingest_document(
    file: UploadFile,
    service: IngestionService = Depends(Provide[Container.ingestion_service]),
) -> DocumentDigestionResponse:
    try:
        file_content = await file.read()
        file_bytes_io = BytesIO(file_content)
        file_name = file.filename
        content_type = file.content_type

        if not file_name or content_type is None:
            raise HTTPException(status_code=400, detail="File name and content type are required")

        file_id = service.start_background_ingestion(
            file_name=file_name,
            file=file_bytes_io,
            content_type=content_type
        )
            
        return DocumentDigestionResponse(
            message="Document ingestion started in background",
            file_id=str(file_id),
        )

    except Exception as e:
        logger.error("Error while ingesting document: %s", e)

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail="Could not start background document ingestion"
        )
