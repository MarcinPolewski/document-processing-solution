from abc import ABC, abstractmethod

class GenericBlobStorageClient(ABC):

    @abstractmethod
    def upload(self, filename:str, file:bytes) -> str:
        raise NotImplementedError

    @abstractmethod
    def fetch(self, filename:str) -> bytes:
        raise NotImplementedError