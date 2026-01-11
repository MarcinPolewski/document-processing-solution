from __future__ import annotations
from fastapi import status
from core.api.models.find_chunks import FindChunksResponse
from core.api.models.find_chunks import FindChunksRequest
from fastapi.exceptions import HTTPException
from typing import Annotated
from fastapi import APIRouter, Depends, UploadFile
from container import Container
from core.service_layer.file_service import FileService
from dependency_injector.wiring import Provide, inject
from io import BytesIO
from core.api.models.add_file import AddFileResponse, AddFileRequest
from logging import getLogger
import asyncio
import uuid

logger = getLogger(__name__)

router = APIRouter(prefix='/files', tags=['files'])


@router.post('/')
@inject
async def add_file(
    file: UploadFile,
    file_service: FileService = Depends(Provide[Container.file_service]),
) -> AddFileResponse:
    try:
        file_content = await file.read()
        file_name = file.filename

        if not file_name:
            raise HTTPException(status_code=400, detail="File name is required")

        # Generate file_id immediately
        file_id = str(uuid.uuid4())

        # Start processing in background
        asyncio.create_task(file_service.process_file_in_background(file_content, file_name, file_id))

        # Return response immediately
        return AddFileResponse(file_id=file_id)
    except Exception as e:
        logger.error("Error while adding file: %s", e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/{user_id}")
@inject
async def get_user_files(
    user_id: str,
    file_service: FileService = Depends(Provide[Container.file_service]),
):
    return await file_service.get_user_files(user_id)


@router.post("/find-chunks/")
@inject
async def find_chunks_by_text(
    find_request: FindChunksRequest,
    file_service: FileService = Depends(Provide[Container.file_service]),
) -> FindChunksResponse:
    try:
        chunks: list[str] = await file_service.find_chunks_by_text(**find_request.model_dump())
        return FindChunksResponse(
            chunks=chunks,
            limit=find_request.limit,
            offset=find_request.offset
        )
    except Exception as e:
        logger.error("Error while seeking chunks: %s", e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
