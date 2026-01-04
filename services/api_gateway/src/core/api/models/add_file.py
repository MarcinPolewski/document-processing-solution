from fastapi.datastructures import UploadFile
from pydantic import BaseModel 

class AddFileRequest(BaseModel):
    file_name: str
    file: UploadFile

class AddFileResponse(BaseModel):
    file_id: str