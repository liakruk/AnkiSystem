from sqlmodel import SQLModel, Field
from typing import Optional

class SentenceWord(SQLModel, table=True):
    sentence_id: int = Field(foreign_key="sentence.id", primary_key=True)
    word_id: int = Field(foreign_key="word.id", primary_key=True)
    position: int
