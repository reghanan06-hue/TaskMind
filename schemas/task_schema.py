from pydantic import BaseModel
from typing import Literal

class TaskCreate(BaseModel):
    title: str
    status: Literal["done", "not_done"]
    user_id: int
    
class TaskUpdate(BaseModel):
    title: str
    status: Literal["done", "not_done"]
    user_id: int