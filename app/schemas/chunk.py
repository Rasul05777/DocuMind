from pydantic import BaseModel, Field
from datetime import datetime


class ChunkResponse(BaseModel):

    id: str
    document_id: str
    content: str
    chunk_index: int 
    token_count: int

    class Config:
        from_attributes = True
    
class SearchResult(BaseModel):

    document_id: str
    document_title: str
    chunk_content: str    # Найденный текст
    score: float          # Релевантность 0-1
    chunk_index: int
    
    
class ChatResponse(BaseModel):

    answer: str
    sources: list[SearchResult]  # Чанки с текстом
    tokens_used: int