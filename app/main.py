from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.api.v1 import router as api_v1_router
from app.core.config import settings

# Membuat semua tabel di database
Base.metadata.create_all(bind=engine)


# Inisialisasi aplikasi FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="HRIS (Human Resource Information System) API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include API v1 router
app.include_router(api_v1_router)


@app.get("/", tags=["Root"])
def read_root():
    """Root endpoint - Menampilkan pesan selamat datang"""
    return {
        "message": "Selamat datang di HRIS API!",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}