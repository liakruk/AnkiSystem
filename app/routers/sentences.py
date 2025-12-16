from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from app.database import get_session
from app.models.sentence import Sentence
from app.services.sentence_processor import process_sentence

router = APIRouter(prefix="/sentences")

@router.post("/")
def create_sentence(sentence: Sentence, session: Session = Depends(get_session)):
    session.add(sentence)
    session.commit()
    session.refresh(sentence)
    process_sentence(sentence, session)
    session.refresh(sentence)
    return sentence

@router.get("/")
def read_sentences(session: Session = Depends(get_session)):
    statement = select(Sentence)
    results = session.exec(statement).all()
    return results