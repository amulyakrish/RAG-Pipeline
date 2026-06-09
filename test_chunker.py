from app.services.chunker import Chunker

chunker = Chunker(chunk_size=200, overlap=20)
chunks = chunker.chunk_file("data/sample.txt")

print(f"Total chunks: {len(chunks)}")
print()
for i, chunk in enumerate(chunks):
    print(f"--- Chunk {i+1} ---")
    print(chunk)
    print()