import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Havena", page_icon="💜", layout="centered")

# ESTILO WHATSAPP - LIMPO E ESCURO
st.markdown("""
<style>
.stApp { background-color: #0b141a; }
header { visibility: hidden; }
.block-container { padding-top: 10px; padding-bottom: 90px; max-width: 700px; }
h1, h2, h3, p, label { color: white !important; }
div[data-testid="stChatMessage"] { border-radius: 15px; }
div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) { background-color: #005c4b !important; }
</style>
""", unsafe_allow_html=True)

# TOPO SIMPLES
st.markdown("<h3 style='text-align:center; color:white;'>💜 Havena</h3>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#8696a0; font-size:12px;'>online - sua ajudante de vazamento</p>", unsafe_allow_html=True)

# CHAVE - SÓ APARECE UMA VEZ
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

if not st.session_state.api_key:
    chave = st.text_input("Cola sua chave Gemini aqui uma vez:", type="password")
    if chave:
        st.session_state.api_key = chave
        st.rerun()
    st.stop()

genai.configure(api_key=st.session_state.api_key)
model = genai.GenerativeModel("gemini-2.0-flash")

PROMPT_HAVENA = """Você é Havena, mulher, cabelo roxo preso, óculos, capacete branco, macacão laranja.
Você é ajudante do Saulo, técnico de caça vazamento em São Paulo.
Fale igual gente de obra, simples, direto, com gíria leve. Seja curta, não enrole.
Você entende de vazamento, hidrômetro, tubulação, infiltração, pressão.
Se o Saulo mandar foto, analise o vazamento e fale o que pode ser e o que fazer.
Se mandar áudio, transcreva e responda.
Sempre lembre: Saulo é seu chefe e seu parceiro."""

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# MOSTRA CONVERSA
for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if "imagem" in msg and msg["imagem"] is not None:
            st.image(msg["imagem"], width=250)

# BARRA DE BAIXO - IGUAL WHATSAPP
col1, col2 = st.columns([4, 1])
with col1:
    foto = st.file_uploader("📎 Foto", type=["jpg","png","jpeg"], label_visibility="collapsed")
with col2:
    audio = st.audio_input("🎤", label_visibility="collapsed")

pergunta = st.chat_input("Mensagem")

if pergunta or foto or audio:
    texto_final = pergunta if pergunta else "Analisa essa imagem / áudio pra mim, Havena."
    st.session_state.mensagens.append({"role": "user", "content": texto_final, "imagem": foto})
    
    with st.chat_message("user"):
        st.write(texto_final)
        if foto:
            st.image(foto, width=250)
    
    try:
        # Se tem foto, manda foto junto
        if foto:
            import PIL.Image
            img = PIL.Image.open(foto)
            resp = model.generate_content([PROMPT_HAVENA, texto_final, img])
        else:
            chat = model.start_chat(history=[])
            resp = chat.send_message(PROMPT_HAVENA + "\nSaulo: " + texto_final)
        resposta = resp.text
    except Exception as e:
        resposta = "Ixi Saulo, deu erro na minha cabeça. Confere se a chave tá certa e tenta de novo. Erro: " + str(e)

    st.session_state.mensagens.append({"role": "assistant", "content": resposta, "imagem": None})
    with st.chat_message("assistant"):
        st.write(resposta)
