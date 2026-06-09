# app/services/vector_store.py
import chromadb
from app.config import settings

# ChromaDB client — stores data locally on disk
# Creates a folder called "chroma_db" in your project
chroma_client = chromadb.PersistentClient(path="./chroma_db")


def get_or_create_collection(collection_name: str):
    """
    Gets existing collection or creates new one.
    
    Collection = a named group of embeddings
    Think of it like a table in a database
    
    Each document you index gets its own collection.
    e.g. "kafka_docs", "resume", "company_policy"
    """
    return chroma_client.get_or_create_collection(
        name=collection_name,
        metadata={"hnsw:space": "cosine"}
        # cosine similarity = measures angle between vectors
        # better for text than euclidean distance
    )


def store_embeddings(
    collection_name: str,
    chunks: list[str],
    embeddings: list[list[float]],
):
    """
    Stores text chunks + their embeddings in ChromaDB.
    Called once during document indexing.
    
    chunks     → original text pieces
    embeddings → vector representation of each chunk
    """
    collection = get_or_create_collection(collection_name)

    # ChromaDB needs a unique ID for each chunk
    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.add(
        ids=ids,
        documents=chunks,      # original text
        embeddings=embeddings, # vector representation
    )

    print(f"Stored {len(chunks)} chunks in collection '{collection_name}'")


def search_similar(
    collection_name: str,
    query_embedding: list[float],
    top_k: int = None,
) -> list[str]:
    """
    Finds the most semantically similar chunks to a query.
    
    query_embedding → vector of the user's question
    top_k           → how many chunks to return
    
    Returns the actual text of the most similar chunks
    — not the embeddings themselves.
    """
    if top_k is None:
        top_k = settings.top_k_results

    collection = get_or_create_collection(collection_name)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )

    # results["documents"] is a list of lists
    # [[chunk1, chunk2, chunk3]]
    # we take [0] because we sent one query
    return results["documents"][0]


def delete_collection(collection_name: str):
    """
    Deletes a collection — used when re-indexing a document.
    """
    try:
        chroma_client.delete_collection(collection_name)
        print(f"Deleted collection '{collection_name}'")
    except Exception:
        pass  # collection didn't exist, that's fine