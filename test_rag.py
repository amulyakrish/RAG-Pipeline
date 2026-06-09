from app.services.rag import index_document, query_document

# Load sample document
with open("data/sample.txt", "r") as f:
    text = f.read()

# Index it
print("Indexing document...")
num_chunks = index_document(text, "kafka_docs")
print(f"Indexed {num_chunks} chunks")

# Query 1 — answer exists in document
print("\n--- Query 1 ---")
result = query_document("What are the four core Kafka APIs?", "kafka_docs")
print("Answer:", result["answer"])
print("\nSource chunks used:")
for i, chunk in enumerate(result["source_chunks"]):
    print(f"  Chunk {i+1}: {chunk[:80]}...")

# Query 2 — answer does NOT exist in document
print("\n--- Query 2 ---")
result = query_document("Who is the CEO of Kafka?", "kafka_docs")
print("Answer:", result["answer"])