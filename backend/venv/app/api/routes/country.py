from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from crud.country import create_country, get_all_countries, get_country
from schemas.country import CountryCreate, CountryResponse

router = APIRouter(prefix="/country", tags=["Country"])


from core.database import get_db

@router.post("/", response_model=CountryResponse)
def add_country(country: CountryCreate, db: Session = Depends(get_db)):
    return create_country(db, country.country_name, country.wins, country.last_participation_year, country.last_participation_pos)


@router.get("/", response_model=list[CountryResponse])
def read_countries(db: Session = Depends(get_db)):
    return get_all_countries(db)


@router.get("/{country_id}", response_model=CountryResponse)
def read_country(country_id: int, db: Session = Depends(get_db)):

    country = get_country(db, country_id)

    if country is None:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return country