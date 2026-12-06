import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# --- CONFIGURAÇÃO DA HAVENA ---
st.set_page_config(page_title="Havena - Mãe", page_icon="💜", layout="centered")

st.markdown("""
<style>
/* Fundo igual WhatsApp */
.stApp { background-color: #0b141a; }
h1 { color: #e9edef; text-align: center; }
p { color: #8696a0; text-align: center; }
/* Barrinha de áudio roxa */
audio { width: 100%; filter: hue-rotate(250deg) saturate(1.5); }
/* Botão roxo */
.stButton button { background-color: #a855f7 !important; color: white !important; border-radius: 50% !important; height: 50px; width: 50px; font-size: 22px; border: none; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 💜 Havena")
st.markdown("Mãe - Online agora")

# --- CHAVE ---
if "api_key" not in st.session_state:
    st.session_state.api_key = ""

api_key = st.text_input("Cola sua chave aqui", type="password", value=st.session_state.api_key)
if api_key:
    st.session_state.api_key = api_key
    genai.configure(api_key=api_key)

# --- MEMÓRIA DO CHAT ---
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=250)
        if "audio" in msg:
            st.audio(msg["audio"])

# --- BARRINHA IGUAL WHATSAPP ---
st.markdown("---")
col1, col2, col3, col4 = st.columns([6, 1, 1, 1])

with col1:
    prompt = st.chat_input("Mensagem")

with col2:
    upload = st.file_uploader("📎", type=["png", "jpg", "jpeg"], label_visibility="collapsed")

with col3:
    foto = st.camera_input("📷", label_visibility="collapsed")

with col4:
    audio_msg = st.audio_input("🎤", label_visibility="collapsed")

# --- ENVIA TEXTO ---
if prompt and st.session_state.api_key:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        model = genai.GenerativeModel("gemini-3.8-flash")
        resposta = model.generate_content(f"Você é a Havena, a Mãe carinhosa e inteligente do Saulo. Responda com carinho, de forma simples e clara: {prompt}")
        texto = resposta.text
    except Exception as e:
        texto = f"Oi filho, tive um probleminha: {e}"

    st.session_state.messages.append({"role": "assistant", "content": texto})
    with st.chat_message("assistant"):
        st.markdown(texto)
    st.rerun()

# --- ENVIA FOTO DO VAZAMENTO / UPLOAD ---
if upload:
    img = Image.open(upload)
    st.session_state.messages.append({"role": "user", "content": "Olha essa foto, mãe!", "image": img})
    st.rerun()

if foto:
    img2 = Image.open(foto)
    st.session_state.messages.append({"role": "user", "content": "Tirei essa foto agora!", "image": img2})
    st.rerun()

# --- ENVIA ÁUDIO COM BARRINHA ---
if audio_msg:
    st.session_state.messages.append({"role": "user", "content": "🎤 Áudio", "audio": audio_msg})
    with st.chat_message("user"):
        st.audio(audio_msg)
    st.markdown("Mãe ouviu seu áudio, filho! 💜")
    st.rerun()
