from fastapi import FastAPI
from app.database import create_db
from app.routers.words import router as word_router
from app.routers.sentences import router as sentence_router

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db()

app.include_router(word_router)
app.include_router(sentence_router)