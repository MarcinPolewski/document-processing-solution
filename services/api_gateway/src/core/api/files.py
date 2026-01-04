from __future__ import annotations
from fastapi.exceptions import HTTPException
from typing import TYPE_CHECKING

from typing import Annotated
from fastapi import APIRouter, Depends
from container import Container
from core.service_layer.file_service import FileService
from dependency_injector.wiring import Provide, inject
from io import BytesIO
from core.api.models.add_file import AddFileResponse, AddFileRequest


router = APIRouter(prefix='/files', tags=['files'])


@router.post('/')
@inject
async def add_file(
    add_file_request: AddFileRequest,
    file_service: Annotated[FileService, Depends(Provide[Container.file_service])],
) -> AddFileResponse:
    try:
        file_content = await add_file_request.file.read()
        file_bytes_io = BytesIO(file_content)
        file_name = add_file_request.file_name
        file_id = await file_service.ingest_file(file=file_bytes_io, file_name=file_name)
        
        return AddFileResponse(file_id=file_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



