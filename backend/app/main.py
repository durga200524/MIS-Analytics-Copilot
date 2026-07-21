from fastapi import FastAPI

from app.database import Base, engine
from app import models
from app.routes import upload
from app.routes import analytics
from app.routes import dashboard

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="MIS Analytics Copilot",
    version="1.0.0",
    description="Enterprise AI Solution for Real Estate MIS Analytics"
)

# Register all API routes
app.include_router(upload.router)
app.include_router(analytics.router)
app.include_router(dashboard.router)


@app.get("/")
def root():
    return {
        "message": "MIS Analytics Copilot API is Running 🚀"
    }