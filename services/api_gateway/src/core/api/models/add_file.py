from pydantic import BaseModel 

class AddFileRequest(BaseModel):
    file_name: str

class AddFileResponse(BaseModel):
    file_id: str