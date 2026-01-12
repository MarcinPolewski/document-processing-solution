from infrastructure import repository
from domain import GenericBlobStorageClient

class BlobStorageService:
    
    _repository: GenericBlobStorageClient

    def __init__(self):
        self._repository = repository
    
    def upload(self, filename:str, file:bytes) -> str:

        if not filename or not file:
            raise ValueError("filename and file required")
        
        url = self._repository.upload(filename=filename, file=file)
        return url
    
    def fetch(self, filename:str) -> bytes:

        if not filename:
            raise ValueError("filename and file required")
        
        file = self._repository.fetch(filename)
        return file