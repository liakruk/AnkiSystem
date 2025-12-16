import streamlit as st
import requests

# Configuração da Página
st.set_page_config(page_title="Anki Interativo", layout="centered")
st.title("🇩🇪 Anki Interativo")

# URL do seu Backend (API)
API_URL = "http://127.0.0.1:8000"

# --- ABA 1: ADICIONAR NOVA FRASE ---
st.header("Adicionar Nova Frase")

with st.form("new_sentence_form"):
    text_de = st.text_input("Frase em Alemão", placeholder="Ex: Der Mann trinkt Wasser")
    text_pt = st.text_input("Tradução em Português", placeholder="Ex: O homem bebe água")
    submitted = st.form_submit_button("Salvar Frase")

    if submitted:
        if text_de and text_pt:
            # Envia para a API
            payload = {"text_de": text_de, "text_pt": text_pt, "difficulty": 1}
            try:
                response = requests.post(f"{API_URL}/sentences/", json=payload)
                if response.status_code == 200:
                    st.success("Frase salva e processada com sucesso! 🧠")
                    # Mostra o que a IA fez
                    st.json(response.json())
                else:
                    st.error(f"Erro ao salvar: {response.text}")
            except Exception as e:
                st.error(f"Erro de conexão: {e}")
        else:
            st.warning("Preencha os dois campos!")

# --- ABA 2: VER O BANCO DE DADOS ---
st.divider()
st.header("📚 Frases no Banco")

if st.button("Atualizar Lista"):
    try:
        response = requests.get(f"{API_URL}/sentences/")
        sentences = response.json()
        
        for sentence in sentences:
            with st.expander(f"🇩🇪 {sentence['text_de']}"):
                st.write(f"🇧🇷 {sentence['text_pt']}")
                st.caption(f"ID: {sentence['id']}")
    except:
        st.error("O Backend parece estar desligado.")