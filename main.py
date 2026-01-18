"""
FastAPI Data Analytics Service - Main Application Entry Point

This is the main FastAPI application that serves analytics endpoints
for the Subscription Tracker platform.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from core.database import connect_to_mongo, close_mongo_connection
from api.v1.analytics import router as analytics_router

app = FastAPI(
    title="Data Analytics Service",
    description="Backend microservice for subscription analytics and insights",
    version="1.0.0",
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(analytics_router, prefix="/api/v1/analytics", tags=["analytics"])


@app.on_event("startup")
async def startup_event():
    """Initialize database connection on startup"""
    await connect_to_mongo()


@app.on_event("shutdown")
async def shutdown_event():
    """Close database connection on shutdown"""
    await close_mongo_connection()


@app.get("/")
async def root():
    """Root endpoint for health check"""
    return {
        "service": "Data Analytics Service",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}
