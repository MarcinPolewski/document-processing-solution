from pydantic import BaseModel
from fastapi import UploadFile

class DocumentDigestionRequest(BaseModel):
    file_name: str 
    file: UploadFile 

class DocumentDigestionResponse(BaseModel):
    message: str
    file_id: str