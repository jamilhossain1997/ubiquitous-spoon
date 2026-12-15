
from pathlib import Path
from app.services.pdf_service import extract_pdf_text

pdf_path = Path("sample.pdf")

with open(pdf_path, "rb") as file:
    pdf_content = file.read()

result = extract_pdf_text(pdf_content)

print("Total pages:", result["total_pages"])
print("Total characters:", result["total_characters"])

print("\nExtracted text:")
print(result["text"])

print("\nPage details:")
for page in result["pages"]:
    print(f"Page {page['page']}: {len(page['text'])} characters")
