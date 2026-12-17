from pydantic import BaseModel
from typing import Literal

class TaskCreate(BaseModel):
    title: str
    status: Literal["completed", "pending"]

class TaskUpdate(BaseModel):
    title: str
    status: Literal["completed", "pending"]