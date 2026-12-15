
import logging

from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.ingestion_service import ingest_pdf

router = APIRouter()

logger = logging.getLogger(__name__)

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB
READ_CHUNK_SIZE = 1024 * 1024     # 1 MB


@router.get("/")
async def list_documents():
    return {
        "success": True,
        "message": "Document module is ready",
        "documents": []
    }


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    try:
        # 1. Validate filename
        if not file.filename or not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed"
            )

        # 2. Read file in smaller pieces
        file_content = bytearray()

        while True:
            data = await file.read(READ_CHUNK_SIZE)

            if not data:
                break

            file_content.extend(data)

            # Stop immediately if file exceeds 10 MB
            if len(file_content) > MAX_FILE_SIZE:
                raise HTTPException(
                    status_code=413,
                    detail="File size must not exceed 10 MB"
                )

        # 3. Check empty file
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
            result = ingest_pdf(bytes(file_content))

        except Exception:
            logger.exception("PDF processing failed")

            raise HTTPException(
                status_code=422,
                detail="Could not process PDF. It may be corrupted or encrypted."
            )

        # 6. Reject PDFs without extractable text
        if not result["chunks"] or result["total_characters"] == 0:
            raise HTTPException(
                status_code=422,
                detail="No extractable text found in PDF"
            )

        # 7. Return document information
        return {
            "success": True,
            "message": "PDF processed successfully",
            "filename": file.filename,
            "total_pages": result["total_pages"],
            "total_characters": result["total_characters"],
            "total_chunks": result["total_chunks"],
            "chunks": result["chunks"]
        }

    finally:
        # Always close the uploaded file
        await file.close()
