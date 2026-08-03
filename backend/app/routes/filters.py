from fastapi import APIRouter, HTTPException
from pathlib import Path

from app.services.filter_service import get_filters

router = APIRouter()

UPLOAD_DIR = Path("uploads")


@router.get("/filters/{filename}")
def filters(filename: str):
    file_path = UPLOAD_DIR / filename

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="File not found"
        )

    return get_filters(file_path)