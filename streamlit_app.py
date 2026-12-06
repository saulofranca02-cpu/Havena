import streamlit as st
import os

st.set_page_config(
    page_title="Havena",
    page_icon="💜",
    layout="centered"
)

FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO
if not os.path.exists(FOTO):
    AVATAR = "💜"

st.markdown(
    "<style>",
    unsafe_allow_html=True
)
st.markdown(
    ".stApp{background:#000}",
    unsafe_allow_html=True
)
st.markdown(
    "h1{color:#A855F7}",
    unsafe_allow_html=True
)
st.markdown(
    "p{color:white}",
    unsafe_allow_html=True
)
st.markdown(
    "</style>",
    unsafe_allow_html=True
)

if AVATAR != "💜":
    st.image(AVATAR, width=150)

st.markdown(
    "<h1>Havena</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<p>Memoria pra sempre</p>",
    unsafe_allow_html=True
)

if "msgs" not in st.session_state:
    st.session_state.msgs = []

for m in st.session_state.msgs:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if p := st.chat_input("Fala..."):
    st.session_state.msgs.append(
        {"role": "user", "content": p}
    )
    with st.chat_message("user"):
        st.markdown(p)
    r = "Oi Chefe! " + p
    st.session_state.msgs.append(
        {"role": "assistant", "content": r}
    )
    with st.chat_message("assistant"):
        st.markdown(r)
