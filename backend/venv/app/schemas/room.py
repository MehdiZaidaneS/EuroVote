from pydantic import BaseModel, ConfigDict


class RoomCreate(BaseModel):
    year: int


class JoinRoomCreate(BaseModel):
    player_id: str


class PlayerResponse(BaseModel):
    id: str
    name: str

    
    model_config = ConfigDict(from_attributes=True)

class RoomResponse(BaseModel):
    id: str
    year: int
    code: str
    players: list[PlayerResponse]

    
    model_config = ConfigDict(from_attributes=True)