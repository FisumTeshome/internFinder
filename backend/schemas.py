from pydantic import BaseModel
from typing import List

class UserCreate(BaseModel):
    name: str
    skills: List[str]

class UserOut(BaseModel):
    id: int
    name: str
    skills: List[str]
    class Config:
        orm_mode = True

class InternshipCreate(BaseModel):
    title: str
    description: str
    tags: List[str]

class InternshipOut(BaseModel):
    id: int
    title: str
    description: str
    tags: List[str]
    class Config:
        orm_mode = True
