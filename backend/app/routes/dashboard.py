import os

from fastapi import APIRouter, HTTPException
from app.services.dashboard_service import dashboard_summary

router = APIRouter()


@router.get("/dashboard/{filename}")
def get_dashboard(filename: str):
    file_path = os.path.join("uploads", filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    return dashboard_summary(file_path)