from enum import Enum



class DocumentStatus(str, Enum):
    PENDING = "pending"
    PROCESSIING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class FileType(str, Enum):
    PDF = "pdf"
    TXT = "txt"
    DOCX = "docx"
    MD = "md"

