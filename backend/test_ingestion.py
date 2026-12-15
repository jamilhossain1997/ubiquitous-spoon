
from pathlib import Path
from app.services.ingestion_service import ingest_pdf

pdf_path = Path("sample.pdf")

file_content = pdf_path.read_bytes()

result = ingest_pdf(file_content)

print("Total pages:", result["total_pages"])
print("Total characters:", result["total_characters"])
print("Total chunks:", result["total_chunks"])

for index, chunk in enumerate(result["chunks"], start=1):
    print(f"\nChunk {index}:")
    print(chunk)
