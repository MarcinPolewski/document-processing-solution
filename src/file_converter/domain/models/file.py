from pydantic import BaseModel


class Document(BaseModel):
    document_id: str
    document_name: str
    document_type: str | None = None
    content: str  # might not be the best solution for long term
