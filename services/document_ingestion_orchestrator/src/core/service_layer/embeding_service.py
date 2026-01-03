from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from core.infrastructure.embedding_model.embedding_model import EmbeddingModel


class EmbeddingService:
    def __init__(self, embedding_model: EmbeddingModel) -> None:
        self._embedding_model = embedding_model

    def generate_embeddings_for_chunks(self, chunks: list[str]) -> list[list[float]]:
        return self._embedding_model.get_embeddings(chunks)
