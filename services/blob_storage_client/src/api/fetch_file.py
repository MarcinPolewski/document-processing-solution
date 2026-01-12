from fastapi import APIRouter, status, HTTPException, Query
from domain import FetchResponse
from service import blob_storage_service

router = APIRouter(prefix="/fetchFile", tags=["fetch"])


@router.get("", status_code=status.HTTP_200_OK, response_model=FetchResponse)
def fetch_file(filename: str = Query(...)):
    try:
        file = blob_storage_service.fetch(filename)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Error",
        )

    return FetchResponse(file=file)