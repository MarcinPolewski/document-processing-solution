from __future__ import annotations
from typing import TYPE_CHECKING
from dependency_injector.wiring import inject, Provide
from core.domain.file_metadata import FileMetadata
from fastapi import APIRouter, status, Depends
from container import Container
import uuid

if TYPE_CHECKING:
    from core.service.file_metadata_storage_service import FileMetadataService

router = APIRouter(prefix="/files", tags=["file metadata"])


@router.post("/", status_code=status.HTTP_200_OK, response_model=FileMetadata)
@inject
async def add_file(
    file: FileMetadata,
    service: FileMetadataService = Depends(Provide[Container.file_metadata_service])
):
    return await service.add_file_metadata(
        file_id=file.id,
        user_id=file.user_id,
        original_filename=file.original_filename,
        content_type=file.content_type,
    )


@router.get("/{user_id}", status_code=status.HTTP_200_OK, response_model=list[FileMetadata])
@inject
async def get_user_files(
    user_id: str,
    service: FileMetadataService = Depends(Provide[Container.file_metadata_service])
):
    return await service.get_user_files(user_id)


@router.patch("/status/{file_id}", status_code=status.HTTP_200_OK)
@inject
async def update_file(
    file_id: uuid.UUID,
    status: str,
    service: FileMetadataService = Depends(Provide[Container.file_metadata_service])
):
    await service.update_processing_status(file_id, status)
    return {"status": "ok"}
