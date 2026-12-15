
from app.services.pdf_service import extract_pdf_text
from app.services.chunking import chunk_text


def ingest_pdf(file_content: bytes) -> dict:
    pdf_data = extract_pdf_text(file_content)

    all_chunks = []
    chunk_index = 0

    # Process each PDF page separately
    for page in pdf_data["pages"]:
        page_text = page["text"]

        if not page_text:
            continue

        page_chunks = chunk_text(
            page_text,
            chunk_size=500,
            overlap=100
        )

        for chunk in page_chunks:
            all_chunks.append({
                "chunk_index": chunk_index,
                "page_number": page["page"],
                "content": chunk
            })

            chunk_index += 1

    return {
        "total_pages": pdf_data["total_pages"],
        "total_characters": pdf_data["total_characters"],
        "total_chunks": len(all_chunks),
        "chunks": all_chunks
    }
