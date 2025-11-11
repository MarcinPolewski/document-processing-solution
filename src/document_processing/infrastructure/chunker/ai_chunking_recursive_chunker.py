from document_processing.domain.chunker import Chunker
from ai_chunking import RecursiveTextSplitter

class AiChunkingRecursiveChunker(Chunker):
    def __init__(self):
        self._text_splitter = RecursiveTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            separators=RecursiveTextSplitter.la
        )


    def chunk(self, document: str) -> list[str]:
        return self._text_splitter.chunk_text(document)