from pydantic import BaseModel
from typing import Optional

class IndexRequest(BaseModel):
    text: str
    collection_name: str = "default"

class IndexFileRequest(BaseModel):
    filename: str = "sample.txt"

class IndexResponse(BaseModel):
    collection_name: str
    chunks_indexed: int
    message: str

class QueryRequest(BaseModel):
    question: str
    collection_name: str = "sample" # matches "sample.txt" → "sample"

class QueryResponse(BaseModel):
    question: str
    answer: str
    source_chunks: list[str]