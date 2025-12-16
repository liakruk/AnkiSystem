import spacy
from sqlmodel import Session, select
from app.models.word import Word
from app.models.sentence_word import SentenceWord
from app.services.frequency import get_frequency

# --- 1. Carregamento da IA (Modelo de Alemão) ---
# Tenta carregar o modelo. Se não tiver, avisa como baixar.
try:
    nlp = spacy.load("de_core_news_sm")
except OSError:
    print("⚠️  ERRO: Modelo de alemão não encontrado!")
    print("👉 Pare o servidor e rode: python -m spacy download de_core_news_sm")
    raise

def process_sentence(sentence, session: Session):
    """
    Processa a frase usando NLP (spaCy) para identificar gramática e lemas.
    """
    # Analisa a frase inteira com a IA
    doc = nlp(sentence.text_de)
    
    # Contador para saber a posição da palavra na frase (0, 1, 2...)
    current_position = 0

    for token in doc:
        # Pula pontuação (., ?, !) e espaços vazios
        if token.is_punct or token.is_space:
            continue

        # --- 2. Extração Inteligente ---
        # token.lemma_ -> Pega a raiz (ex: "ging" vira "gehen")
        # token.pos_   -> Pega a classe gramatical (ex: "VERB")
        lemma_clean = token.lemma_.lower()
        pos_tag = token.pos_

        # --- 3. Lógica de Banco de Dados ---
        
        # A) Verifica se a palavra JÁ existe no banco
        statement = select(Word).where(Word.lemma == lemma_clean)
        word = session.exec(statement).first()

        # B) Se não existe, cria uma nova
        if not word:
            # Calcula a frequência usando seu serviço frequency.py
            freq_score = get_frequency(lemma_clean)
            
            word = Word(
                lemma=lemma_clean,
                meaning_pt="",       # Futuro: conectar com tradutor
                pos=pos_tag,         # AGORA VAI SALVAR "VERB", "NOUN", etc.
                frequency=freq_score
            )
            session.add(word)
            session.commit()
            session.refresh(word) # Recarrega para pegar o ID gerado

        # C) Cria o vínculo (Link) entre a Frase e a Palavra
        # Isso diz: "Na frase X, a palavra Y aparece na posição Z"
        link = SentenceWord(
            sentence_id=sentence.id,
            word_id=word.id,
            position=current_position
        )
        session.add(link)
        
        # Avança a posição para a próxima palavra
        current_position += 1

    # Salva todos os vínculos de uma vez
    session.commit()


'''
def extract_words(text: str):
    # simples de propósito
    return re.findall(r"\b\w+\b", text.lower())

def process_sentence(sentence, session: Session):
    words = extract_words(sentence.text_de)

    for position, raw_word in enumerate(words):
        statement = select(Word).where(Word.lemma == raw_word)
        word = session.exec(statement).first()

        if not word:
            word = Word(
                lemma=raw_word,
                meaning_pt="",
                pos="unknown",
                frequency=get_frequency(raw_word)
            )
            session.add(word)
            session.commit()
            session.refresh(word)

        link = SentenceWord(
            sentence_id=sentence.id,
            word_id=word.id,
            position=position
        )
        session.add(link)

    session.commit()
'''