from fastapi import APIRouter, status, HTTPException
from domain import UploadRequest, UploadResponse
from service import blob_storage_service

router = APIRouter(prefix="/uploadFile", tags=["upload"])

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UploadResponse)
def upload_file(payload: UploadRequest):
    filename = payload.filename
    file = payload.file
    try:
        url = blob_storage_service.upload(filename=filename, file=file)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal Error")
    return UploadResponse(url=url)
