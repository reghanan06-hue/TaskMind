from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)
    age: int = Field(ge=0)


class UserUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100) #vérifie que le carractere nom entre 2 et 100 .
    email: EmailStr
    age: int = Field(ge=0) #vérifie que l'âge est supérieur ou égal à zéro.


# LOGIN
class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    age: int

    model_config = ConfigDict(from_attributes=True)