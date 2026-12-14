from fastapi import APIRouter

router = APIRouter()


@router.post("/")
async def chat():
    return {
        "success": True,
        "message": "AI chat module is ready"
    }