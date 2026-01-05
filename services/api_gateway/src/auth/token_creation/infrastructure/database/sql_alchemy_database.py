
from auth.token_creation.domain.user import User
from sqlalchemy import Table, Column, String, MetaData, DateTime
from sqlalchemy.orm import registry


metadata = MetaData()
mapper_registry = registry()

users_table = Table(
    "users",
    metadata,
    Column("id", String, primary_key=True, index=True),
    Column("username", String, unique=True, index=True, nullable=False),
    Column("email", String, unique=True, index=True, nullable=False),
    Column("hashed_password", String, nullable=False),
 
    Column("created_at", DateTime(timezone=True), nullable=False),
    Column("updated_at", DateTime(timezone=True), nullable=True),
)

# Flag to prevent multiple mappings
_mappers_initialized = False

def run_mappers():
    global _mappers_initialized
    if not _mappers_initialized:
        mapper_registry.map_imperatively(User, users_table)
        _mappers_initialized = True
    
