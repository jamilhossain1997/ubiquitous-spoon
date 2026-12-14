
from fastapi import FastAPI, HTTPException
from app.core.config import settings
from app.api.router import api_router
from app.core.exceptions import http_exception_handler
from app.core.logging import setup_logging, logger 

setup_logging()
logger.info("KnowledgeHub AI application starting...")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

app.add_exception_handler(
    HTTPException,
    http_exception_handler
)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    logger.info("Root endpoint accessed")
    return {
        "message": "Welcome to KnowledgeHub AI",
        "version": settings.APP_VERSION
    }


@app.get("/test-error")
async def test_error():
    raise HTTPException(
        status_code=404,
        detail="Test error handler working"
    )
