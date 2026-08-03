import os

from fastapi import APIRouter, HTTPException, Query
from app.services.location_summary_service import location_summary

router = APIRouter()


@router.get("/location-summary/{filename}")
def get_location_summary(
    filename: str,
    project: str | None = Query(None),
    developer: str | None = Query(None),
    location: str | None = Query(None),
    status: str | None = Query(None),
    search: str | None = Query(None),
):
    file_path = os.path.join("uploads", filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    result = location_summary(
        file_path=file_path,
        project=project,
        developer=developer,
        location=location,
        status=status,
        search=search,
    )

    return result