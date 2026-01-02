from fastapi import APIRouter
from domain import UploadRequest
from service import blob_storage_service

router = APIRouter(prefix="/uploadFile", tags=["upload"])

@router.post("/")
async def upload_file(payload: UploadRequest):
    filename = payload.filename
    file = payload.file
    return blob_storage_service.upload(filename=filename, file=file)
