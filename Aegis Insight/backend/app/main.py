"""
Aegis Insight - ML-Powered Gaming Performance Analysis Platform
Backend Application Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.routes import health, video, analysis, insights, statistics, export

# Startup/shutdown event handlers
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage app lifecycle - startup and shutdown"""
    # Startup
    print("🚀 Aegis Insight Backend Starting...")
    print(f"Environment: {settings.environment}")
    print(f"Debug: {settings.debug}")
    yield
    # Shutdown
    print("🛑 Aegis Insight Backend Shutting Down...")

# Create FastAPI app
app = FastAPI(
    title="Aegis Insight API",
    description="Multi-modal ML platform for gaming performance analysis",
    version="0.1.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(video.router, prefix="/api/v1", tags=["video"])
app.include_router(analysis.router, prefix="/api/v1", tags=["analysis"])
app.include_router(insights.router, prefix="/api/v1", tags=["insights"])
app.include_router(statistics.router, prefix="/api/v1", tags=["statistics"])
app.include_router(export.router, prefix="/api/v1", tags=["export"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Aegis Insight API",
        "version": "0.1.0",
        "status": "running"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    )
