from sqlmodel import SQLModel, create_engine, Session
import os

# Define o nome do arquivo do banco de dados
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

# Cria a conexão (engine)
connect_args = {"check_same_thread": False}
engine = create_engine(sqlite_url, connect_args=connect_args)

# --- A FUNÇÃO QUE ESTAVA FALTANDO ---
def create_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session