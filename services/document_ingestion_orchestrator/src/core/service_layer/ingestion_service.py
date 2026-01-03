from __future__ import annotations
from core.infrastructure.vector_storage_client.vector_storage_client import VectorStorageClient
from core.infrastructure.blob_storage_client.blob_storage_client import BlobStorageClient
from typing import TYPE_CHECKING
from uuid import  uuid4

if TYPE_CHECKING:
    from io import BytesIO
    from core.service_layer.conversion_service import ConversionService
    from core.service_layer.chunking_service import ChunkingService
    from core.service_layer.embeding_service import EmbeddingService
    from uuid import UUID




class IngestionService:
    def __init__(
        self,
        conversion_service: ConversionService,
        chunking_service: ChunkingService,
        embedding_service: EmbeddingService,
        blob_storage_client: BlobStorageClient,
        vector_storage_client: VectorStorageClient,
    ) -> None:
        self._chunking_service = chunking_service
        self._embedding_service = embedding_service
        self._file_conversion_service = conversion_service
        self._blob_storage_client = blob_storage_client
        self._vector_storage_client = vector_storage_client

    async def _store_original_document(self,file_id: UUID, file_name: str, file: BytesIO) -> None:
        await self._blob_storage_client.upload_file(file_id=file_id, file_name=file_name, file=file)

    async def _store_chunks_to_vector_storage(self, file_id: UUID, file: BytesIO) -> None:
        markdown_content = self._file_conversion_service.convert_file_to_markdown(file)
        chunks = self._chunking_service.chunk_document(markdown_content)
        embeddings = self._embedding_service.generate_embeddings_for_chunks(chunks)  # noqa: F841

        for chunk, embedding in zip(chunks, embeddings):
            await self._vector_storage_client.store_vector(file_id, chunk, embedding)

    async def ingest_document(self, file_name: str, file: BytesIO) -> None:
        new_file_id = uuid4()
        await self._store_original_document(new_file_id, file_name, file)

      