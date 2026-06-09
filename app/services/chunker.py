# app/services/chunker.py

class Chunker:
    def __init__(self, chunk_size: int = 500, overlap: int = 50):
        """
        chunk_size → max characters per chunk
        overlap    → how many characters to repeat between chunks

        Why overlap?
        If a sentence spans the boundary of two chunks,
        overlap ensures context is not lost at the edges.

        Example with chunk_size=20, overlap=5:
        Text:    "Kafka is a streaming platform used widely"
        Chunk 1: "Kafka is a streaming"
        Chunk 2: "eaming platform used"  ← starts 5 chars back
        Chunk 3: "t used widely"
        """
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk_text(self, text: str) -> list[str]:
        """
        Splits raw text into overlapping chunks.
        """
        chunks = []
        start = 0

        while start < len(text):
            end = start + self.chunk_size

            # get the chunk
            chunk = text[start:end]

            # clean whitespace
            chunk = chunk.strip()

            if chunk:
                chunks.append(chunk)

            # move start forward by (chunk_size - overlap)
            # this creates the overlap with the next chunk
            start += self.chunk_size - self.overlap

        return chunks

    def chunk_file(self, filepath: str) -> list[str]:
        """
        Reads a text file and chunks it.
        """
        with open(filepath, "r", encoding="utf-8") as f:
            text = f.read()
        return self.chunk_text(text)