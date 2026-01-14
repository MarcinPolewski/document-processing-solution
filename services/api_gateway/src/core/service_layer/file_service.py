from __future__ import annotations
from typing import TYPE_CHECKING

from io import BytesIO
from logging import getLogger

if TYPE_CHECKING:
    from core.infrastructure.file_digestion_client.file_digestion_client import FileDigestionClient
    from core.infrastructure.file_ingestion_client.file_ingestion_client import FileIngestionClient
    from core.infrastructure.file_metadata_client.file_metadata_client import FileMetadataClient

logger = getLogger(__name__)


class FileService:
    def __init__(
        self,
        file_ingestion_client: FileIngestionClient,
        file_digestion_client: FileDigestionClient,
        file_metadata_client: FileMetadataClient
    ):
        self._file_ingestion_client = file_ingestion_client
        self._file_digestion_client = file_digestion_client
        self._file_metadata_client = file_metadata_client

    async def ingest_file(self, file: BytesIO, file_name: str) -> str:
        file_id = await self._file_ingestion_client.ingest_file(file=file, file_name=file_name)
        return file_id

    async def get_user_files(self, user_id: str):
        return await self._file_metadata_client.get_user_files(user_id)

    async def find_chunks_by_text(self, text_query: str, limit: int, offset: int):
        list_of_chunks: list[str] = await self._file_digestion_client.find_chunks_by_text(text_query=text_query, limit=limit, offset=offset)
        return list_of_chunks
