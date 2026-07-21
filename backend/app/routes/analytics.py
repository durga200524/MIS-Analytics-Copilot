import os

from fastapi import APIRouter, HTTPException
from app.services.excel_reader import read_excel

router = APIRouter()

@router.get("/analyze/{filename}")
def analyze_excel(filename: str):
    file_path = os.path.join("uploads", filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    return read_excel(file_path)