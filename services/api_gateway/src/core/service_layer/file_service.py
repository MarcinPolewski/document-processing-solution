from __future__ import annotations
from typing import TYPE_CHECKING

from io import BytesIO

if TYPE_CHECKING:
    from core.infrastructure.file_ingestion_client.file_ingestion_client import FileIngestionClient

class FileService:
    def __init__(self, file_ingestion_client: FileIngestionClient):
        self._file_ingestion_client = file_ingestion_client

    async def ingest_file(self, file: BytesIO, file_name: str) -> str :
        file_id= await self._file_ingestion_client.ingest_file(file=file, file_name=file_name)
        return file_id