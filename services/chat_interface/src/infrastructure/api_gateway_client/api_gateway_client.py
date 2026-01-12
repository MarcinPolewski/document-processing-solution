from abc import ABC, abstractmethod

class APIGatewayClient(ABC):
    @abstractmethod
    async def login(self, email: str, password: str) -> str:
        """Authenticate the user and return a token."""
        ...
    @abstractmethod
    async def register(self, email: str, password: str, username: str) -> str:
        """Register a new user and return a token."""
        ...


    @abstractmethod
    async def find_chunks(self, token: str,related_text: str, top_k: int = 5) -> list:
        """Find relevant text chunks based on the related text."""
        ...