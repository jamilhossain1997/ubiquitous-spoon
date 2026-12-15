
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.ingestion_service import ingest_pdf

router = APIRouter()

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB


@router.get("/")
async def list_documents():
    return {
        "success": True,
        "message": "Document module is ready",
        "documents": []
    }


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    # 1. Validate file extension
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # 2. Read uploaded file
    file_content = await file.read()

    # 3. Validate file size
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 10 MB"
        )

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    # 4. Validate PDF signature
    if not file_content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    # 5. Process PDF
    try:
        result = ingest_pdf(file_content)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not process PDF file"
        )

    # 6. Return document information
    return {
        "success": True,
        "message": "PDF processed successfully",
        "filename": file.filename,
        "total_pages": result["total_pages"],
        "total_characters": result["total_characters"],
        "total_chunks": result["total_chunks"],
        "chunks": result["chunks"]
    }
