from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from core.infrastructure.chunker.chunker import Chunker


class ChunkingService:
    def __init__(self, chunker: Chunker) -> None:
        self._chunker = chunker

    def chunk_document(self, document: str) -> list[str]:
        return self._chunker.chunk(document)
