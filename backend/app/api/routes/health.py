from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "KnowledgeHub AI",
        "version": "1.0.0"
    }