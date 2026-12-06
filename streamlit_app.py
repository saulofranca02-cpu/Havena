import streamlit as st
import google.generativeai as genai
from PIL import Image

st.set_page_config(page_title="Havena UP", page_icon="💜")

st.markdown("# 💜 Havena UP")
st.markdown("**Assistente do CHEFE Saulo Franca - Online**")
st.divider()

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

st.markdown("📎 Mandar foto ou audio:")
c1, c2 = st.columns(2)
with c1:
    foto = st.file_uploader("Foto", type=["png", "jpg", "jpeg"], label_visibility="collapsed", key="f1")
with c2:
    audio = st.audio_input("Audio", label_visibility="collapsed", key="a1")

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

texto = st.chat_input("Mensagem para a Havena... Fala ai, Chefe!")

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

st.markdown("---")
st.markdown("Havena UP Avancada - Feita para o Chefe Saulo Franca")
