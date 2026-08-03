import os

from fastapi import APIRouter, HTTPException, Query
from app.services.drilldown_service import drilldown_data

router = APIRouter()


@router.get("/drilldown/{filename}")
def get_drilldown_data(
    filename: str,
    project: str | None = Query(None),
    developer: str | None = Query(None),
    location: str | None = Query(None),
    status: str | None = Query(None),
    month: str | None = Query(None),
    search: str | None = Query(None),
):
    file_path = os.path.join("uploads", filename)

    if not os.path.exists(file_path):
        raise HTTPException(
            status_code=404,
            detail="File not found."
        )

    return drilldown_data(
    file_path=file_path,
    project=project,
    developer=developer,
    location=location,
    status=status,
    month=month,
    search=search,
)