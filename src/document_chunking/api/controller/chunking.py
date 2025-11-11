from fastapi import APIRouter 
from document_chunking.service_layer.chunking_service import ChunkingService
from document_chunking.container import Container
from dependency_injector.wiring import Provide, inject
from document_chunking.api.models.chunking import ChunkRequest, ChunkResponse

from fastapi import HTTPException

router = APIRouter(prefix="/chunking", tags=["chunking"])



@router.post("/chunk")
@inject
async def chunk_document(
    chunk_request: ChunkRequest,
    chunking_service: ChunkingService = Provide[Container.chunking_service],
    ):
    
    try:
        return chunking_service.chunk_document(chunk_request)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        