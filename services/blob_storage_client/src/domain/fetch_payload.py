from pydantic import BaseModel

class FetchRequest:
    filename: str

class FetchResponse:
    file: bytes