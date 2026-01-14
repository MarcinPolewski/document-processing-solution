from core.domain.generic_file_metadata_storage_client import GenericFileMetadataStorageClient
from core.domain.file_metadata import FileMetadata
from core.infrastructure.file_metadata_model import FileMetadataORM
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlalchemy.future import select
from sqlalchemy import update
import uuid


def to_orm(file: FileMetadata) -> FileMetadataORM:
    return FileMetadataORM(
        id=file.id,
        user_id=file.user_id,
        original_filename=file.original_filename,
        content_type=file.content_type,
        processing_status=file.processing_status,
        created_at=file.created_at,
    )


def to_domain(file_orm: FileMetadataORM) -> FileMetadata:
    return FileMetadata(
        id=file_orm.id,
        user_id=file_orm.user_id,
        original_filename=file_orm.original_filename,
        content_type=file_orm.content_type,
        processing_status=file_orm.processing_status,
        created_at=file_orm.created_at,
    )


class FileMetadataStorageClient(GenericFileMetadataStorageClient):
    def __init__(self, db_url: str) -> None:
        self.engine = create_async_engine(db_url, echo=True)
        self.Session = sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)

    async def add_file(self, file: FileMetadata) -> None:
        async with self.Session() as session:
            orm_obj = to_orm(file)
            session.add(orm_obj)
            await session.commit()

    async def get_user_files(self, user_id: str) -> list[FileMetadata]:
        async with self.Session() as session:
            result = await session.execute(select(FileMetadataORM).where(FileMetadataORM.user_id == user_id))
            files_orm = result.scalars().all()
            return [to_domain(f) for f in files_orm]

    async def get_file_by_id(self, file_id: uuid.UUID) -> FileMetadata | None:
        async with self.Session() as session:
            result_file = await session.execute(select(FileMetadataORM).where(FileMetadataORM.id == file_id))
            file_orm = result_file.scalars().first()
            if file_orm is None:
                return None
            return to_domain(file_orm)

    async def update_file(self, file: FileMetadata) -> None:
        async with self.Session() as session:
            await session.execute(
                update(FileMetadataORM)
                .where(FileMetadataORM.id == file.id)
                .values(
                    original_filename=file.original_filename,
                    content_type=file.content_type,
                    processing_status=file.processing_status,
                )
            )
            await session.commit()
