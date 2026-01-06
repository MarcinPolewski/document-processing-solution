from __future__ import annotations
from core.domain.chunk import Chunk

from typing import Final

from pgvector.sqlalchemy import Vector
from sqlalchemy import Column, DateTime, Integer, MetaData, String, Table, Text, func, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy.orm import registry

EMBEDDING_DIM: Final[int] = 384

mapper_registry = registry()
metadata = MetaData()

document_embeddings = Table(
    "document_embeddings",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("file_id", String(length=255), nullable=False),
    Column("chunk_text", Text, nullable=True),
    Column("embedding", Vector(EMBEDDING_DIM), nullable=False),
    Column("metadata", JSONB, nullable=True),
    Column("created_at", DateTime(timezone=True), server_default=func.now(), nullable=False),
)



def run_mappers():
    mapper_registry.map_imperatively(Chunk, document_embeddings)
    
