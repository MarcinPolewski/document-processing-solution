from document_ingestion_orchestrator.domain.chunker import Chunker
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language


class LangChainRecursiveChunker(Chunker):
    def __init__(self) -> None:
        separators = RecursiveCharacterTextSplitter.get_separators_for_language(Language.MARKDOWN)
        self._text_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=0, separators=separators)

    def chunk(self, document: str) -> list[str]:
        return self._text_splitter.split_text(document)
