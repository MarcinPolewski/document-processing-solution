
from auth.token_creation.domain.user import User
from sqlalchemy import Table, Column, String, MetaData, DateTime
from sqlalchemy.orm import registry


metadata = MetaData()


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


def run_mappers():
    mapper_registry = registry()
    mapper_registry.map_imperatively(User, users_table)
    
