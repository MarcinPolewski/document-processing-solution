from io import BytesIO
from document_ingestion_orchestrator.domain.file_converter import FileConverter
from document_ingestion_orchestrator.domain.document_processor import DocumentProcessor
from document_ingestion_orchestrator.domain.vector_storage_service import VectorStore
from document_ingestion_orchestrator.domain.blob_storage import BlobStorage


class IngestionService:
    def __init__(
        self,
        file_converter: FileConverter,
        document_processor: DocumentProcessor,
        vector_store: VectorStore,
        blob_storage: BlobStorage,
    ) -> None:
        self._file_converter = file_converter
        self._document_processor = document_processor
        self._vector_store = vector_store
        self._blob_storage = blob_storage

    def ingest_document(self, file: BytesIO) -> None:
        document_id = 'some_unique_id'
        self._blob_storage.store_file(document_id, file)
        markdown_content = self._file_converter.convert_file_to_markdown(file)
        chunks_with_embeddings = self._document_processor.process_document(markdown_content)

        for chunk, embedding in chunks_with_embeddings:
            self._vector_store.store_embedding(document_id, embedding, chunk)

