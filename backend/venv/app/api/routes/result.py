from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session


from crud.result import (
    create_result,
    get_results_by_year,
    get_results_by_country
)
from schemas.result import ResultsCreate, ResultsResponse

router = APIRouter(prefix="/results", tags=["Results"])


from core.database import get_db

@router.post("/", response_model=ResultsResponse)
def create_result_route(
    result: ResultsCreate,
    db: Session = Depends(get_db)
):
    new_result = create_result(
        db,
        result.country_id,
        result.points,
        result.position,
        result.year,
        result.artist,
        result.song,
        result.info,
        result.img
    )

    if new_result is None:
        raise HTTPException(status_code=404, detail="Country not found")

    return new_result

@router.get("/year/{year}", response_model=list[ResultsResponse])
def get_results_for_year(year: int,db: Session = Depends(get_db)):
    return get_results_by_year(db, year)


@router.get("/country/{country_id}", response_model=list[ResultsResponse])
def get_results_for_country(country_id: int,db: Session = Depends(get_db)):
    return get_results_by_country(db, country_id)