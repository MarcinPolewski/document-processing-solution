from dataclasses import dataclass
from datetime import datetime
from typing import Optional
import uuid


@dataclass
class FileMetadata:
    id: uuid.UUID
    user_id: str
    original_filename: str
    content_type: Optional[str] = None
    blob_url: Optional[str] = None
    processing_status: str = "PENDING"
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
