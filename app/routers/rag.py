from fastapi import APIRouter, HTTPException
from app.models.schemas import (
    IndexRequest, IndexFileRequest, IndexResponse,
    QueryRequest, QueryResponse
)
from app.services.rag import index_document, query_document
import os

router = APIRouter(prefix="/rag", tags=["rag"])


@router.post("/index", response_model=IndexResponse)
def index(request: IndexRequest):
    try:
        num_chunks = index_document(request.text, request.collection_name)
        return IndexResponse(
            collection_name=request.collection_name,
            chunks_indexed=num_chunks,
            message=f"Successfully indexed {num_chunks} chunks"
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/index-file", response_model=IndexResponse)
def index_file(request: IndexFileRequest):
    """
    Indexes a file from the server's data/ folder.
    Collection name is auto-generated from filename.
    User only needs to provide the filename.
    """
    try:
        filepath = f"data/{request.filename}"

        if not os.path.exists(filepath):
            raise HTTPException(
                status_code=404,
                detail=f"File '{request.filename}' not found in data/ folder"
            )

        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()

        # auto-generate collection name from filename
        # "sample.txt" → "sample"
        collection_name = request.filename.replace(".txt", "").replace(" ", "_")

        num_chunks = index_document(text, collection_name)

        return IndexResponse(
            collection_name=collection_name,
            chunks_indexed=num_chunks,
            message=f"Successfully indexed '{request.filename}' into '{collection_name}'"
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    try:
        result = query_document(request.question, request.collection_name)
        return QueryResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))