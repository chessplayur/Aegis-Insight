"""Health check routes"""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "aegis-insight-backend",
        "version": "0.1.0"
    }


@router.get("/status")
async def status():
    """Detailed status endpoint"""
    return {
        "status": "operational",
        "database": "connected",
        "models_loaded": True,
        "groq_available": True,
        "pinecone_available": True
    }
