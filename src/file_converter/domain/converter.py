from abc import ABC, abstractmethod

class FileConverter(ABC):
    @abstractmethod
    def convert_to_markdown(self, file)-> str:
        ...