from pydantic import BaseModel, ConfigDict
from typing import Optional

from schemas.country import CountryResponse


class PointsCreate(BaseModel):
    points: int


class PositionCreate(BaseModel):
    position: int


class PointsResponse(BaseModel):
    id: int
    points: int
    position: Optional[int]
    player_id: str
    room_id: str
    country: CountryResponse

    
    model_config = ConfigDict(from_attributes=True)