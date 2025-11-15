from document_ingestion_orchestrator.domain.embedding_model import EmbeddingModel
from sentence_transformers import SentenceTransformer


class SentenceTransformersEmbeddingModel(EmbeddingModel):
    def __init__(self, model_name: str = '') -> None:
        self._model = SentenceTransformer('all-MiniLM-L6-v2')

    def get_embeddings(self, chunks: list[str]) -> list[list[float]]:
        embedding = self._model.encode(chunks)
        return embedding.tolist()
