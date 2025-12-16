from sqlmodel import SQLModel, Field
from typing import Optional

class Sentence(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    text_de: str
    text_pt: str
    audio_url: Optional[str] = None
    difficulty: int = 1
