RAG Pipeline
├── Chunking — splitting documents into searchable pieces
├── Embeddings — converting text to vectors (3072 dimensions)
├── Vector DB — storing and searching by semantic similarity
├── Cosine similarity — finding meaning, not just keywords
├── Grounded generation — LLM answers only from retrieved context
└── Honest fallback — "I don't know" when answer not in document

Production Thinking
├── Auto-generating collection names from filenames
├── Separating indexing phase from query phase
└── Returning source chunks — so user knows where answer came from

used chromadb as vector store
cosine similarity based retrieval for relevant vector similarity
actual vectors are augmented to the prompt.
