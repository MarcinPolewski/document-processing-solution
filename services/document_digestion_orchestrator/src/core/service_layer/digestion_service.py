
from uuid import UUID
from core.infrastructure.vector_storage_client.vector_storage_client import VectorStorageClient
from core.infrastructure.embedding_model.embedding_model import EmbeddingModel
from core.infrastructure.blob_storage_client.blob_storage_client import BlobStorageClient
from core.api.models import FindChunksResponse

class DigestionService:
    def __init__(self, blob_storage_client:BlobStorageClient, embedding_model: EmbeddingModel, vector_storage_client: VectorStorageClient):
        self._blob_storage_client = blob_storage_client
        self._embedding_model = embedding_model
        self._vector_storage_client = vector_storage_client

    def _text_to_embedding(self, text: str) -> list[float]:
        list_of_embeddings = self._embedding_model.get_embeddings([text])
        return list_of_embeddings[0]

    async def get_chunks(self, text_query: str, limit: int, offset: int):
        embedding = self._text_to_embedding(text=text_query)

        chunks = await self._vector_storage_client.get_chunks_by_embedding(embedding=embedding, limit=limit, offset=offset)

        return chunks

    async def get_file_id_by_text_query(self, text_query: str, limit: int, offset: int) -> list[str]:
        embedding = self._text_to_embedding(text=text_query)

        chunks = await self._vector_storage_client.get_chunks_by_embedding(embedding=embedding, limit=limit, offset=offset)

        return [chunk.file_id for chunk in chunks]


    async def get_file_by_id(self, file_id: UUID):
        result = await self._blob_storage_client.get_file_by_id(file_id=file_id)
        return result