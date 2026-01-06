from datetime import datetime
from typing import Optional

class Chunk:
    def __init__(
        self,
        file_id: str,
        chunk_text: str,
        embedding: list[float],
        metadata: Optional[dict] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        self.file_id = file_id
        self.chunk_text = chunk_text
        self.embedding = embedding
        self.metadata = metadata
        self.created_at = created_at
        self.updated_at = updated_at