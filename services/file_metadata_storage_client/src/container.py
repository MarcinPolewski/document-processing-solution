import os
from service.file_metadata_storage_service import FileMetadataService
from infrastructure.file_metadata_storage_client import FileMetadataStorageClient

db_user = os.environ.get("METADATA_DB_LOGIN")
db_password = os.environ.get("METADATA_DB_PASSWORD")
db_host = os.environ.get("METADATA_DB_HOST", "file_metadata_db")
db_port = os.environ.get("METADATA_DB_PORT", "5432")
db_name = os.environ.get("METADATA_DB_DATABASE_NAME", "file_metadata_db")

db_url = f"postgresql+asyncpg://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"


class Container:
    def __init__(self, db_url: str):
        self.db_client = FileMetadataStorageClient(db_url)
        self.file_metadata_service = FileMetadataService(self.db_client)


container = Container(db_url=db_url)


def get_file_metadata_service() -> FileMetadataService:
    return container.file_metadata_service
