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
        markdown_content = self._file_converter.convert_file_to_markdown(file)
        chunk_embedding_pairs = self._document_processor.process_document(markdown_content)

        document_id = 'some_unique_id'

        # Store the embedding and processed content in the vector store
        self._vector_store_service.store_embedding(document_id, dummy_embedding, processed_content)
