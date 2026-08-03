import os

from fastapi import APIRouter, HTTPException
from app.services.revenue_analysis_service import revenue_analysis

router = APIRouter()


@router.get("/revenue-analysis/{filename}")
def get_revenue_analysis(filename: str):

    file_path = os.path.join("uploads", filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    return revenue_analysis(file_path)