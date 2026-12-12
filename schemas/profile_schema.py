
from pydantic import BaseModel, Field, ConfigDict


class ProfileCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    bio: str
    city: str
    country: str
    user_id: int


class ProfileUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    bio: str
    city: str
    country: str


class ProfileResponse(BaseModel):
    id: int
    name: str
    bio: str
    city: str
    country: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)
