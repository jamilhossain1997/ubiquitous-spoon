
from pathlib import Path
from app.services.ingestion_service import ingest_pdf

pdf_path = Path("sample.pdf")
file_content = pdf_path.read_bytes()

result = ingest_pdf(file_content)

print("Total pages:", result["total_pages"])
print("Total characters:", result["total_characters"])
print("Total chunks:", result["total_chunks"])

for chunk in result["chunks"]:
    print(f"\nChunk index: {chunk['chunk_index']}")
    print(f"Page number: {chunk['page_number']}")
    print(f"Content: {chunk['content']}")
