class DocumentStorageServiceLayer:
    def __init__(self) -> None: ...
    def store_embedding(self, document_id: str, embedding: list[float], text: str) -> None:
        # self._fake_db.append({'document_id': document_id, 'embedding': embedding, 'text': text})
        ...

    def search(self, query_embedding: list[float], top_k: int) -> list:
        # Dummy search implementation
        # return self._fake_db[:top_k]
        return []
