class DocumentStorageServiceLayer:

    def __init__(self) -> None:
        ...
    
    def store_processed_document(self, document_id: str, processed_content: str) -> None:
        ...