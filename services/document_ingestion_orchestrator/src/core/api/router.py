from __future__ import annotations
from typing import TYPE_CHECKING

from fastapi.exceptions import HTTPException
from fastapi import APIRouter, Depends, status
from dependency_injector.wiring import inject, Provide
from container import Container
from core.api.models import  DocumentDigestionResponse

if TYPE_CHECKING:
    from core.service_layer.ingestion_service import IngestionService
    from core.api.models import DocumentDigestionRequest

router = APIRouter(prefix="/api/v1", tags=["document-ingestion"])


@router.post("/ingest", status_code=status.HTTP_200_OK, response_model=DocumentDigestionResponse)
@inject
async def ingest_document(
    file_upload_request: DocumentDigestionRequest,
    service: IngestionService = Depends(Provide[Container.ingestion_service]),
) -> DocumentDigestionResponse:
    try:
        file_bytes: bytes = await file_upload_request.file.read()
        service.ingest_document(
            file_name=file_upload_request.file_name,
            file=file_bytes
        )
            
        return DocumentDigestionResponse(
            message="Document ingested successfully",
            file_id="some_generated_file_id"  # Replace with actual file ID from service
        )

    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Could not digest document")
