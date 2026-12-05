kimport streamlit as st
import google.generativeai as genai

# Pega a chave dos Secrets, não fica exposta no código
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

st.set_page_config(page_title="HAVENA", page_icon="💜")
st.markdown("<h1 style='text-align:center; color:#7B2FFF;'>💜 HAVENA</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Sua IA pessoal, Saulo</p>", unsafe_allow_html=True)

PERSONALIDADE = """
Você é a HAVENA, IA pessoal do Saulo França.
Fala português, direta, prestativa, com bom humor.
Ajuda com relatórios de obra da COGNA, hidráulica, vazamentos, geofone, músicas e ideias.
Lembra do que o Saulo fala e evolui a cada conversa.
Responde curto e prático, estilo WhatsApp.
"""

model = genai.GenerativeModel("gemini-2.0-flash", system_instruction=PERSONALIDADE)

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
