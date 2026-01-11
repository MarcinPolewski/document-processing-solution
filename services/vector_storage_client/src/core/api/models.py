from pydantic import BaseModel, ConfigDict
from fastapi import UploadFile
from typing import Union
import numpy as np

class AddChunkRequest(BaseModel):
    model_config = ConfigDict(arbitrary_types_allowed=True)
    
    file_id: str
    chunk: str
    embedding: list[Union[float, np.float32, np.float64]]



class SearchChunksRequest(BaseModel):
    embedding: list[float]
    limit: int
    offset: int 