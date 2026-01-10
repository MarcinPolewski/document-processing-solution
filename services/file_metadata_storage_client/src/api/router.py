from service.file_metadata_storage_service import FileMetadataService
from domain.file_metadata import FileMetadata
from fastapi import APIRouter, status, Depends
from container import get_file_metadata_service
import uuid


router = APIRouter(prefix="/files", tags=["file metadata"])


@router.post("/", status_code=status.HTTP_200_OK, response_model=FileMetadata)
async def add_file(file: FileMetadata, service: FileMetadataService = Depends(get_file_metadata_service)):
    return await service.add_file_metadata(
        file_id=file.id,
        user_id=file.user_id,
        original_filename=file.original_filename,
        content_type=file.content_type,
        blob_url=file.blob_url
    )


@router.get("/{user_id}", status_code=status.HTTP_200_OK, response_model=list[FileMetadata])
async def get_user_files(user_id: str, service: FileMetadataService = Depends(get_file_metadata_service)):
    return await service.get_user_files(user_id)


@router.patch("/status/{file_id}", status_code=status.HTTP_200_OK)
async def update_file(
    file_id: uuid.UUID,
    status: str, service: FileMetadataService = Depends(get_file_metadata_service)
):
    await service.update_processing_status(file_id, status)
    return {"status": "ok"}
