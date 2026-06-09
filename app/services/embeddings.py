# app/services/embeddings.py
from google import genai
from app.config import settings

client = genai.Client(api_key=settings.gemini_api_key)


def embed_text(text: str) -> list[float]:
    """
    Converts a single string into a vector (list of floats).
    
    "Kafka is a streaming platform" → [0.2, 0.8, 0.1, 0.9, ...]
    
    These numbers capture the MEANING of the text.
    Similar meaning = similar numbers.
    """
    response = client.models.embed_content(
        model=settings.embedding_model,
        contents=text,
    )
    return response.embeddings[0].values


def embed_batch(texts: list[str]) -> list[list[float]]:
    """
    Converts a list of strings into a list of vectors.
    Used during indexing to embed all chunks at once.
    """
    embeddings = []
    for text in texts:
        embedding = embed_text(text)
        embeddings.append(embedding)
    return embeddings