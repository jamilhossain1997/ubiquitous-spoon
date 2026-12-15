
from app.services.chunking import chunk_text

sample_text = """
KnowledgeHub AI is an enterprise knowledge assistant.
RAG stands for Retrieval-Augmented Generation.
It helps AI systems retrieve relevant information.
Documents are split into smaller chunks.
Each chunk can later be converted into embeddings.
Those embeddings are stored in a vector database.
The system retrieves relevant chunks when users ask questions.
"""

chunks = chunk_text(
    sample_text,
    chunk_size=100,
    overlap=20
)

print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")
    print(chunk)
    print("Characters:", len(chunk))
