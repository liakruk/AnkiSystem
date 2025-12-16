from sqlmodel import SQLModel, Field
from typing import Optional

class Word(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    lemma: str
    meaning_pt: str
    pos: str
    frequency: float
