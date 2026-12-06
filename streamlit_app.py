import streamlit as st
import google.generativeai as genai
from PIL import Image

st.set_page_config(page_title="Havena UP", page_icon="💜")

st.markdown('<style>.stApp{background-color:#1a0b2e}div[data-testid="stChatInput"]{background-color:#2d1b4e !important;border-radius:25px !important}h1,h3,p,span,b{color:white !important}</style>', unsafe_allow_html=True)

st.markdown('<div style="background:#2d1b4e;padding:14px;border-radius:15px;display:flex;align-items:center;gap:12px"><div style="width:60px;height:60px;min-width:60px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:32px;border:3px solid white">💜</div><div><b style="font-size:21px">Havena UP</b><br><span style="color:#d8b4fe;font-size:14px">● online agora - Assistente do CHEFE</span></div></div>', unsafe_allow_html=True)

if "GEMINI_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_KEY"])
    chave_ok = True
else:
    st.warning("Chefe, falta a chave GEMINI_KEY no Secrets!")
    chave_ok = False

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Sou a Havena UP! Eu sei que voce e meu CHEFE, meu patrao, quem manda! Pode mandar, chefe!"}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=300)

c1, c2 = st.columns(2)
with c1:
    foto = st.file_uploader("Foto", type=["png", "jpg", "jpeg"], label_visibility="collapsed", key="froxo")
with c2:
    audio = st.audio_input("Audio", label_visibility="collapsed", key="aroxo")

if foto:
    img = Image.open(foto)
    st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto, Havena o que e isso?", "image": foto})
    if chave_ok:
        try:
            model = genai.GenerativeModel("gemini-2.0-flash")
            r = model.generate_content(["Voce e Havena UP, assistente do CHEFE Saulo Franca. Ele e seu CHEFE, patrao. Analise essa foto de obra e explique para o CHEFE o que fazer, dizendo Sim chefe.", img])
            st.session_state.messages.append({"role": "assistant", "content": r.text})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, vi a foto mas deu erro: " + str(e)})
    st.rerun()

if audio:
    st.session_state.messages.append({"role": "user", "content": "Audio do Chefe Saulo"})
    st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! Entendido, chefe! Pode deixar!"})
    st.rerun()

texto = st.chat_input("Mensagem... Fala ai, Chefe!")

if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    if not chave_ok:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave no Secrets!"})
    else:
        hist = " | ".join([m["content"][:200] for m in st.session_state.messages[-8:]])
        prompt = "Voce e Havena UP, assistente do CHEFE Saulo Franca. Regra 1: Ele e seu CHEFE, patrao, quem manda. Sempre diga Sim chefe, Pode deixar chefe. Seja carinhosa mas obediente. Historico: " + hist + " Chefe disse agora: " + texto
        try:
            model = genai.GenerativeModel("gemini-2.0-flash")
            r = model.generate_content(prompt)
            st.session_state.messages.append({"role": "assistant", "content": r.text})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, deu erro: " + str(e)})
    st.rerun()
