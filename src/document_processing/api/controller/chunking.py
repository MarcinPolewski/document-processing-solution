from fastapi import APIRouter
from document_processing.service_layer.chunking_service import ChunkingService
from document_processing.container import Container
from dependency_injector.wiring import Provide, inject
from document_processing.api.models.chunking import ChunkRequest, ChunkResponse

from fastapi import HTTPException

router = APIRouter(prefix='/chunking', tags=['chunking'])


# @router.post('/chunk')
# @inject
# async def chunk_document(
#     chunk_request: ChunkRequest,
#     chunking_service: ChunkingService = Provide[Container.chunking_service],
# ) -> ChunkResponse:
#     try:
#         return chunking_service.chunk_document(chunk_request)

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
