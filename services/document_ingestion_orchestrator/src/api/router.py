from fastapi import APIRouter, File, UploadFile, Depends
from dependency_injector.wiring import inject, Provide
from service_layer.ingestion_service import IngestionService
from container import Container

router = APIRouter(prefix="/api/v1", tags=["document-ingestion"])


@router.post("/ingest")
@inject
async def ingest_document(
    file: UploadFile = File(...),
    service: IngestionService = Depends(Provide[Container.ingestion_service]),
) -> dict:
    """
    Ingest a document for processing.
    
    Args:
        file: The uploaded document file
        service: Injected ingestion service
        
    Returns:
        dict: Success response with processing status
    """
    file_content = await file.read()
    result = service.ingest_document(file_content)
    
    return {
        "message": "Document ingested successfully",
        "filename": file.filename,
        "content_type": file.content_type,
        "size": file.size,
        "status": "processed"
    }
