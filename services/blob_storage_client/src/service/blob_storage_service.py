from infrastructure import repository
from domain import GenericBlobStorageClient

class BlobStorageService:
    
    _repository: GenericBlobStorageClient

    def __init__(self):
        self._repository = repository
    
    def upload(self, filename:str, file:bytes) -> str:
        self._repository.upload(filename=filename, file=file)