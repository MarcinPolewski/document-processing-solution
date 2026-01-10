from __future__ import annotations
from core.infrastructure.vector_storage_client.vector_storage_client import VectorStorageClient
from core.infrastructure.blob_storage_client.blob_storage_client import BlobStorageClient
from core.infrastructure.file_metadata_storage_client.file_metadata_storage_client import FileMetadataStorageClient
from typing import TYPE_CHECKING
from uuid import uuid4
from logging import getLogger
import asyncio

if TYPE_CHECKING:
    from io import BytesIO
    from core.service_layer.conversion_service import ConversionService
    from core.service_layer.chunking_service import ChunkingService
    from core.service_layer.embeding_service import EmbeddingService
    from uuid import UUID

logger = getLogger(__name__)


class IngestionService:
    def __init__(
        self,
        conversion_service: ConversionService,
        chunking_service: ChunkingService,
        embedding_service: EmbeddingService,
        blob_storage_client: BlobStorageClient,
        vector_storage_client: VectorStorageClient,
        file_metadata_storage_client: FileMetadataStorageClient,
    ) -> None:
        self._chunking_service = chunking_service
        self._embedding_service = embedding_service
        self._file_conversion_service = conversion_service
        self._blob_storage_client = blob_storage_client
        self._vector_storage_client = vector_storage_client
        self._file_metadata_storage_client = file_metadata_storage_client

    async def _store_original_document(self, file_id: UUID, file_name: str, file: BytesIO) -> None:
        await self._blob_storage_client.upload_file(file_id=file_id, file_name=file_name, file=file)
        logger.debug(f"File of id {file_id} stored in blob storage.")

    async def _store_chunks_to_vector_storage(self, file_id: UUID, file: BytesIO) -> None:
        markdown_content = self._file_conversion_service.convert_file_to_markdown(file)
        chunks = self._chunking_service.chunk_document(markdown_content)
        embeddings = self._embedding_service.generate_embeddings_for_chunks(chunks)  # noqa: F841

        for chunk, embedding in zip(chunks, embeddings):
            await self._vector_storage_client.store_vector(file_id, chunk, embedding)

        logger.debug(f"Chunks for file id {file_id} stored in vector storage.")

    async def ingest_document(self, file_name: str, file: BytesIO) -> UUID:
        new_file_id = uuid4()
        try:
            await self._file_metadata_storage_client.create_file(
                file_id=new_file_id,
                original_filename=file_name,
                content_type=None,
            )

            await self._store_original_document(new_file_id, file_name, file)

            await self._file_metadata_storage_client.update_status(
                file_id=new_file_id,
                status="PROCESSING",
            )

            await self._store_chunks_to_vector_storage(new_file_id, file)

            await self._file_metadata_storage_client.update_status(
                file_id=new_file_id,
                status="COMPLETED",
            )

            logger.info(f"Ingestion completed for file {new_file_id}")

        except Exception:
            logger.exception(f"Ingestion failed for file {new_file_id}")
            await self._file_metadata_storage_client.update_status(
                file_id=new_file_id,
                status="FAILED",
            )
            raise
        return new_file_id

    def start_background_ingestion(self, file_name: str, file: BytesIO) -> UUID:
        """Start ingesting document in the background without waiting for completion"""
        # Create a new task that runs in the background
        _ = asyncio.create_task(
            self.ingest_document(file_name, file)
        )
        # We don't await the task, allowing it to run in the background
        logger.info(f"Started background ingestion for file {file_name}")

        # Since we can't get the file_id from the background task immediately,
        # we generate one here for immediate response
        file_id = uuid4()
        return file_id
