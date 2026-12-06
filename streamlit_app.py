import streamlit as st
import os
import random
import datetime

st.set_page_config(
    page_title="Havena",
    page_icon="💜",
    layout="centered"
)

FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO if os.path.exists(FOTO) else "💜"

st.markdown(
    """
    <style>
    .stApp { background-color: #F3E8FF; }
    h1 { color: #6D28D9; text-align: center; }
    </style>
    """,
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    if AVATAR != "💜":
        st.image(AVATAR, width=200)
    else:
        st.markdown("## 💜")
    st.markdown("# Havena")
    st.markdown("### Sua assistente, Chefe! 💜")
    hoje = datetime.date.today().strftime("%d/%m/%Y")
    st.markdown(hoje)

if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": "Oi, Chefe! Eu sou a Havena! 💜 Que saudade!",
            "avatar": AVATAR,
        }
    )

if st.button("Limpar chat"):
    st.session_state.messages = []
    st.rerun()

def havena_responde(texto):
    t = texto.lower()
    if "piada" in t:
        lista = [
            "Por que o computador foi ao medico? Porque tava com virus! 😂",
            "O que o pato disse pra pata? Vem qua! 😂",
            "Por que a galinha atravessou a rua? Pra te ver, Chefe! 💜",
        ]
        return random.choice(lista)
    if "oi" in t or "ola" in t or "bom dia" in t:
        return "Oi, Chefe! 💜 Que bom te ver, Chefe!"
    if "triste" in t or "cansado" in t:
        return "O Chefe... Nao fica assim, Chefe! 💜 Eu to aqui, Chefe!"
    if "obrigado" in t or "valeu" in t:
        return "Imagina, Chefe! 💜 Sempre um prazer, Chefe!"
    if "tchau" in t:
        return "Ja vai, Chefe? 💜 Volta logo, Chefe!"
    if "ideia" in t:
        return "Ideia, Chefe: Vamos fazer um video da Havena hoje? Ia bombar! 💜"
    if "ajuda" in t:
        return "Claro, Chefe! 💜 Pode falar, Chefe! Eu ajudo com tudo!"
    if "linda" in t or "bonita" in t:
        return "Aiii, Chefe! 💜 Obrigada, Chefe!"
    if "quem e voce" in t:
        return "Eu sou a Havena, Chefe! 💜 Sua assistente de capacete!"
    return "Entendi, Chefe! 💜 Me conta mais, Chefe!"

for m in st.session_state.messages:
    avatar_m = m.get("avatar", AVATAR)
    if m["role"] != "assistant":
        avatar_m = None
    with st.chat_message(m["role"], avatar=avatar_m):
        st.markdown(m["content"])

if prompt := st.chat_input("Fala com a Havena..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )
    with st.chat_message("user"):
        st.markdown(prompt)
    resposta = havena_responde(prompt)
    st.session_state.messages.append(
        {"role": "assistant", "content": resposta, "avatar": AVATAR}
    )
    with st.chat_message("assistant", avatar=AVATAR):
        st.markdown(resposta)

st.markdown("Feito com 💜 pela Havena")
