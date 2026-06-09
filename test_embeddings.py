from app.services.embeddings import embed_text

embedding = embed_text("Kafka is a streaming platform")

print(f"Type: {type(embedding)}")
print(f"Dimensions: {len(embedding)}")
print(f"First 5 values: {embedding[:5]}")