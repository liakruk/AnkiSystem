from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.models.word import Word

router = APIRouter()

@router.get("/word/{lemma}")
def get_word(lemma: str, session: Session = Depends(get_session)):
    statement = select(Word).where(Word.lemma == lemma)
    word = session.exec(statement).first()
    return word