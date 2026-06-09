# app/services/rag.py
from google import genai
from google.genai import types
from app.config import settings
from app.services.chunker import Chunker
from app.services.embeddings import embed_text, embed_batch
from app.services.vector_store import (
    store_embeddings,
    search_similar,
    delete_collection
)

client = genai.Client(api_key=settings.gemini_api_key)
chunker = Chunker(
    chunk_size=settings.chunk_size,
    overlap=settings.chunk_overlap
)


def index_document(text: str, collection_name: str) -> int:
    """
    INDEXING PHASE — done once when document is uploaded.

    1. Split text into chunks
    2. Embed each chunk
    3. Store in vector DB

    Returns number of chunks indexed.
    """
    # Step 1 — chunk
    chunks = chunker.chunk_text(text)

    # Step 2 — embed
    embeddings = embed_batch(chunks)

    # Step 3 — store (fresh index every time)
    delete_collection(collection_name)
    store_embeddings(collection_name, chunks, embeddings)

    return len(chunks)


def query_document(question: str, collection_name: str) -> dict:
    """
    QUERY PHASE — done every time user asks a question.

    1. Embed the question
    2. Find similar chunks
    3. Build prompt with context
    4. LLM generates answer
    """
    # Step 1 — embed the question
    query_embedding = embed_text(question)

    # Step 2 — retrieve relevant chunks
    relevant_chunks = search_similar(
        collection_name,
        query_embedding,
        top_k=settings.top_k_results
    )

    # Step 3 — build prompt with retrieved context
    # This is the "Augmented" part of RAG
    context = "\n\n".join(relevant_chunks)

    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the provided document."
Do not use any outside knowledge.

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:"""

    # Step 4 — generate answer
    config = types.GenerateContentConfig(
        temperature=0.1,  # very low — we want factual answers
        max_output_tokens=settings.max_tokens,
    )

    response = client.models.generate_content(
        model=settings.gemini_model,
        contents=prompt,
        config=config,
    )

    return {
        "question": question,
        "answer": response.text,
        "source_chunks": relevant_chunks,  # show which chunks were used
    }