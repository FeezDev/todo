from datetime import datetime
from pydantic import BaseModel


class NoteCreate(BaseModel):
    title: str
    content: str


class NoteOut(NoteCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
