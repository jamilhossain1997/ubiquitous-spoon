
from io import BytesIO
from pypdf import PdfReader


def extract_pdf_text(file_content: bytes) -> dict:
    pdf_file = BytesIO(file_content)
    reader = PdfReader(pdf_file)

    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        pages.append({
            "page": page_number,
            "text": text.strip()
        })

    full_text = "\n\n".join(
        page["text"] for page in pages if page["text"]
    )

    return {
        "total_pages": len(reader.pages),
        "total_characters": len(full_text),
        "text": full_text,
        "pages": pages
    }
