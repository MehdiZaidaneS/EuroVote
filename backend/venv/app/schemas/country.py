from pydantic import BaseModel,ConfigDict

class CountryCreate(BaseModel):
    country_name: str
    wins: int
    last_participation_year:int
    last_participation_pos: int


class CountryResponse(BaseModel):
    id: int
    country_name: str
    wins: int
    last_participation_year:int
    last_participation_pos: int

   
    model_config = ConfigDict(from_attributes=True)