from sqlmodel import Session, select
from app.database import engine, create_db
from app.models.word import Word
from app.models.sentence import Sentence
# Se você tiver uma tabela de ligação (Many-to-Many), importe ela aqui também
# from app.models.sentence_word import SentenceWord 

def create_hero_data():
    # Garante que as tabelas existem
    create_db()
    
    with Session(engine) as session:
        # 1. Verifica se já existe para não duplicar
        statement = select(Word).where(Word.lemma == "kommen")
        results = session.exec(statement)
        if results.first():
            print("Dados já existem!")
            return

        # 2. Cria a Palavra (Word)
        # Ajuste os campos abaixo conforme o SEU arquivo models/word.py
        word_kommen = Word(
            lemma="kommen",
            meaning_pt="vir/chegar",
            pos="VERB",
            frequency=500
        )
        session.add(word_kommen)
        
        # 3. Cria a Frase (Sentence)
        # Ajuste os campos conforme o SEU models/sentence.py
        sentence_1 = Sentence(
            text_de="Er wollte mit uns kommen",
            text_pt="Ele queria vir conosco"
        )
        session.add(sentence_1)
        
        # Salva tudo para gerar os IDs
        session.commit()
        session.refresh(word_kommen)
        session.refresh(sentence_1)

        print(f"Criada palavra: {word_kommen.lemma} (ID: {word_kommen.id})")
        print(f"Criada frase: {sentence_1.content}")

        # AQUI FALTARIA O VÍNCULO (Seu modelo SentenceWord)
        # Se você tiver esse modelo, seria algo como:
        # link = SentenceWord(word_id=word_kommen.id, sentence_id=sentence_1.id)
        # session.add(link)
        # session.commit()

if __name__ == "__main__":
    create_hero_data()