
from app.services.pdf_service import extract_pdf_text
from app.services.chunking import chunk_text


def ingest_pdf(file_content: bytes) -> dict:
    # 1. Extract text from PDF
    pdf_data = extract_pdf_text(file_content)

    # 2. Split extracted text into chunks
    chunks = chunk_text(
        pdf_data["text"],
        chunk_size=500,
        overlap=100
    )

    # 3. Return structured document data
    return {
        "total_pages": pdf_data["total_pages"],
        "total_characters": pdf_data["total_characters"],
        "total_chunks": len(chunks),
        "chunks": chunks
    }
