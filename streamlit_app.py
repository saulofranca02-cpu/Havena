import streamlit as st
import os

st.set_page_config(page_title="Havena", page_icon="💜", layout="centered")

# Foto da Havena - já com o nome que o senhor subiu
AVATAR = "IMG-20261206-WA0036.jpg" if os.path.exists("IMG-20261206-WA0036.jpg") else "💜"

st.markdown("""
<style>
.stApp { background-color: #F3E8FF; }
h1 { color: #6D28D9; text-align: center; }
.stChatMessage { border-radius: 15px; }
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([1,2,1])
with col2:
    if AVATAR != "💜":
        st.image(AVATAR, width=150)
    else:
        st.markdown("<h1 style='font-size:80px; text-align:center;'>💜</h1>", unsafe_allow_html=True)
    st.markdown("<h1>Havena</h1>")
    st.markdown("<p style='text-align:center; color:#6D28D9;'>Sua assistente 💜</p>")

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": "Oi, Chefe! Eu sou a Havena! 💜 Como posso te ajudar hoje?", "avatar": AVATAR})

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar=m.get("avatar", AVATAR if
