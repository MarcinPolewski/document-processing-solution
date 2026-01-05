from __future__ import annotations
from docling_core.types.io import BytesIO
from fastapi.datastructures import UploadFile
from typing import TYPE_CHECKING

from fastapi.exceptions import HTTPException
from fastapi import APIRouter, Depends, status
from dependency_injector.wiring import inject, Provide
from container import Container
from core.api.models import  DocumentDigestionResponse

if TYPE_CHECKING:
    from core.api.models import DocumentDigestionRequest

router = APIRouter(tags=["document-ingestion"])


@router.post("/ingest", status_code=status.HTTP_200_OK, response_model=DocumentDigestionResponse)
@inject
async def ingest_document(
    file: UploadFile,
) -> DocumentDigestionResponse:
    return DocumentDigestionResponse(
        message="Document ingestion endpoint is operational",
        file_id="",
    )

    # try:
    #     file_content = await file.read()
    #     file_bytes_io = BytesIO(file_content)
    #     file_name = file.filename

    #     if not file_name:
    #         raise HTTPException(status_code=400, detail="File name is required")

    #     file_id = service.start_background_ingestion(
    #         file_name=file_name,
    #         file=file_bytes_io
    #     )
            
    #     return DocumentDigestionResponse(
    #         message="Document ingestion started in background",
    #         file_id=str(file_id),
    #     )

    # except Exception as e:
    #     raise HTTPException(
    #         status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
    #         detail="Could not start background document ingestion"
    #     )
