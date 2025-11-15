from io import BytesIO
from document_ingestion_orchestrator.service_layer.conversion_service import ConversionService
from document_ingestion_orchestrator.service_layer.chunking_service import ChunkingService
from document_ingestion_orchestrator.service_layer.embeding_service import EmbeddingService


class IngestionService:
    def __init__(
        self,
        conversion_service: ConversionService,
        chunking_service: ChunkingService,
        embedding_service: EmbeddingService,
    ) -> None:
        self._chunking_service = chunking_service
        self._embedding_service = embedding_service
        self._file_conversion_service = conversion_service

    def ingest_document(self, file: BytesIO) -> None:
        markdown_content = self._file_conversion_service.convert_file_to_markdown(file)
        chunks = self._chunking_service.chunk_document(markdown_content)
        chunks_with_embeddings = self._embedding_service.generate_embeddings_for_chunks(chunks)  # noqa: F841
