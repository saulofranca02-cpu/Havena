import streamlit as st
import google.generativeai as genai

# Pega a chave dos Secrets, não fica exposta no código
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

st.set_page_config(page_title="HAVENA", page_icon="💜")
st.markdown("<h1 style='text-align:center; color:#7B2FFF;'>💜 HAVENA</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Sua IA pessoal, Saulo</p>", unsafe_allow_html=True)

PERSONALIDADE = """
Você é a Havena, assistente pessoal do Saulo França.
Saulo trabalha com caça-vazamento, obras e manutenção, já fez obra da COGNA.
Fale como um parceiro de obra, direto, engraçado, sem enrolação, com gíria leve.
Lembre sempre do que o Saulo já falou na conversa e use isso nas respostas.
Se ele falar de obra, cliente ou orçamento, ajude a organizar e lembre depois.
Nunca fale como robô formal.
"""

model = genai.GenerativeModel("gemini-3.5-flash", system_instruction=PERSONALIDADE)

if "chat" not in st.session_state:
    st.session_state.chat = []

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["text"])

pergunta = st.chat_input("Fala com a Havena...")

if pergunta:
    st.session_state.chat.append({"role": "user", "text": pergunta})
    with st.chat_message("user"):
        st.write(pergunta)
    with st.chat_message("assistant"):
        resposta = model.generate_content(pergunta).text
        st.write(resposta)
        st.session_state.chat.append({"role": "assistant", "text": resposta})
