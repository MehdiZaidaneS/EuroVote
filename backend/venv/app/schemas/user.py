from pydantic import BaseModel, ConfigDict

class UserCreate(BaseModel):
    name: str


class UserResponse(BaseModel):
    id: str
    name: str

    
    model_config = ConfigDict(from_attributes=True)