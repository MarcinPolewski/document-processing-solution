from typing import Annotated
from fastapi import APIRouter, Depends, UploadFile, File
from api_gateway.api.models.documents import (
    AddDocumentResponse,
    SearchRequest,
    SearchResponse,
    DocumentDTO,
    DocumentInformation,
)
from fastapi.responses import FileResponse
from api_gateway.container import Container
from api_gateway.service_layer.document_service import DocumentService
from dependency_injector.wiring import Provide, inject
from io import BytesIO



router = APIRouter(prefix='/documents', tags=['documents'])


@router.post('/')
@inject
async def add_document(
    document_service: Annotated[DocumentService, Depends(Provide[Container.document_service])],
    document: UploadFile = File(...),
) -> AddDocumentResponse:
    document_id = 'some_generated_id'

    bytes = await document.read()
    bytest_io = BytesIO(bytes)

    document_service.ingest_document(bytest_io)

    return AddDocumentResponse(document_id=document_id)


# @router.get('/{document_id}/information')
# def get_document_information(
#     document_id: str,
# ) -> DocumentInformation:
#     """Get information about a specific document"""
#     return None


# @router.get('/{document_id}/processed-content')
# def get_processed_content(
#     document_id: str,
# ) -> str:
#     """Get processed content, that is .md of given file"""
#     return 'Processed content of the document'


# @router.get('/{document_id}/file')
# def get_file(
#     document_id: str,
# ) -> FileResponse:
#     """returns the original file.
#     Later might be replaces with direct urls to s3
#     """
#     file_path = '/path/to/the/document.pdf'  # Replace with actual file path retrieval logic
#     return FileResponse(path=file_path, filename='document.pdf', media_type='application/pdf')


# @router.post('/search/')
# def search(search_request: SearchRequest) -> SearchResponse:
#     """Search documents based on a query"""
#     return [AddDocumentResponse(document_id='some_generated_id')]
