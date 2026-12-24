
from fastapi import FastAPI

from backend.app.core.config import settings


app = FastAPI(
    title=settings.app_name,
    description="Enterprise Agentic AI Platform for IT Service Management",
    version=settings.app_version,
    debug=settings.debug
)


@app.get("/")
def root():
    return {
        "application": settings.app_name,
        "version": settings.app_version,
        "status": "running",
        "environment": settings.app_env,
        "domain": "IT Service Management",
        "project": "Forward Deployed Engineering"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ServiceOps AI Backend"
    }
