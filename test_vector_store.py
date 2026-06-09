from app.services.chunker import Chunker
from app.services.embeddings import embed_text, embed_batch
from app.services.vector_store import store_embeddings, search_similar, delete_collection

# Step 1 — chunk the document
chunker = Chunker(chunk_size=200, overlap=20)
chunks = chunker.chunk_file("data/sample.txt")
print(f"Total chunks: {len(chunks)}")

# Step 2 — embed all chunks
print("Embedding chunks...")
embeddings = embed_batch(chunks)
print(f"Embedded {len(embeddings)} chunks")

# Step 3 — store in ChromaDB
delete_collection("kafka_docs")  # fresh start
store_embeddings("kafka_docs", chunks, embeddings)

# Step 4 — search
print("\nSearching for: 'What are Kafka APIs?'")
query_embedding = embed_text("What are Kafka APIs?")
results = search_similar("kafka_docs", query_embedding, top_k=2)

print("\nTop matching chunks:")
for i, chunk in enumerate(results):
    print(f"\n--- Result {i+1} ---")
    print(chunk)