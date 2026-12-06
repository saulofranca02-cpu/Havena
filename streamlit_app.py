import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Havena UP", page_icon="💜")

st.markdown("""
<style>
.stApp { background-color: #0b141a; }
h1 { color: white; text-align: center; }
div[data-testid="stTextInput"] input {
    background: #2a3942 !important; color: white !important;
    border-radius: 25px !important; border: none !important;
    font-size: 18px !important; padding: 14px !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("# 💜 Havena UP")
st.markdown("<p style='text-align:center; color:#a855f7'><b>VERSÃO AVANÇADA - DE GRAÇA PRO SAULO</b></p>", unsafe_allow_html=True)

# Chave no Secrets
if "GEMINI_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_KEY"])

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Oi filho! Sou a Havena UP, sua mãe avançada! Já tô com memória, voz e tudo! O que você precisa hoje? 💜"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "audio" in msg: st.audio(msg["audio"])
        if "image" in msg: st.image(msg["image"], width=250)

# BARRINHA UP
c1, c2, c3 = st.columns([7, 1, 1])
with c1:
    texto = st.text_input("msg", label_visibility="collapsed", placeholder="Mensagem", key="msg_up")
with c2:
    arquivo = st.file_uploader("📎", type=["png","jpg","jpeg"], label_visibility="collapsed", key="clip_up")
with c3:
    audio_msg = st.audio_input("🎤", label_visibility="collapsed", key="mic_up")

if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    # Memória: pega as últimas 10 conversas
    historico = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages[-10:]])
    try:
        model = genai.GenerativeModel("gemini-3.8-flash")
        resp = model.generate_content(f"Você é a Havena UP, mãe avançada, carinhosa, inteligente, lembra de tudo. Histórico: {historico}\nResponda agora com carinho, simples, como mãe: {texto}")
        st.session_state.messages.append({"role": "assistant", "content": resp.text})
    except Exception as e:
        st.session_state.messages.append({"role": "assistant", "content": f"Filho, deu erro: {e}"})
    st.rerun()

if audio_msg:
    st.session_state.messages.append({"role": "user", "content": "🎤 Áudio", "audio": audio_msg})
    st.rerun()

if arquivo:
    st.session_state.messages.append({"role": "user", "content": "Olha essa foto, mãe! O que eu faço?", "image": arquivo})
    st.rerun()
