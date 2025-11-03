from datetime import datetime
from pydantic import BaseModel, Field, field_validator

from app.domain.document_status import DocumentStatus, FileType



class DocumentUpload(BaseModel):
    title: str = Field(..., min_length=1, max_length=255, description="Document name")
    department: str | None = Field(default=None, max_length=50, description="Departamnt")
    year: int | None = Field(default=None, ge=2000, le=2100, description="Год создания документа")

    @field_validator('title')
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('Title cannot be empty or whitespace')
        return v.strip()
    
class DocumentResponse(BaseModel):
    id: str 
    title: str 
    status: DocumentStatus
    file_type: FileType
    file_size_bytes: int    
    department: str | None=None
    year: int | None=None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        use_enum_values = True


class DocumentListItem(BaseModel):
    id: str 
    title: str
    status: DocumentStatus
    department: str | None=None
    chunks_count: int 
    created_at: datetime

    class Config:
        from_attributes = True


class DocumentListResponse(BaseModel):
    documents: list[DocumentListItem]
    total: int
    page: int
    limit: int
    pages: int 


class DocumentStatusResponse(BaseModel):

    document_id: str
    status: DocumentStatus
    progress: int = Field(
        ...,
        ge=0,
        le=100,
        description="Document Processing - (0-100%)"
    )
    chunks_created: int | None=None
    processing_time_sec: float | None=None
    error: str | None=None
    
    class Config:
        from_attributes = True


class TaskResponse(BaseModel):
   
    task_id: str
    document_id: str
    status: str = "processing"
    message: str = "Document is being processed"


class DocumentCreate(BaseModel):
    
    id: str
    title: str
    file_path: str
    file_size_bytes: int
    file_type: FileType
    status: DocumentStatus = DocumentStatus.PENDING
    department: str | None=None
    year: int | None=None


class DocumentUpdate(BaseModel):
    
    title: str | None = Field(None, min_length=1, max_length=255)
    department: str | None = Field(None, max_length=50)
    year: int | None = Field(None, ge=2000, le=2100)
    status: DocumentStatus | None=None
    chunks_count: int | None=None
    error_message: str | None=None