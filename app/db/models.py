from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase, relationship
from sqlalchemy import Text, func, ForeignKey
from datetime import datetime


class Base(DeclarativeBase):
    created_at: Mapped[datetime] = mapped_column(server_default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(server_default=func.now(), onupdate=func.now(), nullable=False)


class Documents(Base):
    __tablename__ = "documents"

    id: Mapped[str] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(nullable=False)
    file_path: Mapped[str] = mapped_column(nullable=False)
    status: Mapped[str]
    department: Mapped[str | None] = mapped_column(nullable=True)
    chunks_count: Mapped[int] = mapped_column(server_default=0)
    file_size_bytes: Mapped[int] 
    file_type: Mapped[str]
    processing_started_at: Mapped[datetime | None] = mapped_column(nullable=True)
    processing_completed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text)
    year: Mapped[int | None] = mapped_column(nullable=True)

    chunks: Mapped[list['Chunks']] = relationship(back_populates='document', cascade="all, delete-orphan")


class Chunks(Base):
    __tablename__ = "chunks"

    id: Mapped[str] = mapped_column(primary_key=True)
    document_id: Mapped[str] = mapped_column(ForeignKey("documents.id", ondelete="CASCADE"))
    content: Mapped[str] = mapped_column(Text)
    chunk_index: Mapped[int] = mapped_column(nullable=False)

    document: Mapped['Documents'] = relationship(back_populates='chunks')   
