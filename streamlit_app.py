import streamlit as st
import os
import random
import datetime

st.set_page_config(page_title="Havena 💜", page_icon="💜", layout="centered")

# ===== FOTO =====
FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO if os.path.exists(FOTO) else "💜"

# ===== ESTILO =====
st.markdown("""
<style>
.stApp { background-color: #F3E8FF; }
h1 { color: #6D28D9; text-align: center; font-size: 42px !important; }
.stChatMessage { border-radius: 18px; padding: 10px; }
div[data-testid="stChatInput"] { border: 2px solid #A855F7; border-radius: 20px; }
</style>
""", unsafe_allow_html=True)

# ===== CABEÇALHO =====
col1, col2, col3 = st.columns([1,2,1])
with col2:
    if AVATAR != "💜":
        st.image(AVATAR, width=200)
    else:
        st.markdown("<h1 style='font-size:100px;'>💜</h1>", unsafe_allow_html=True)
    st.markdown("<h1>Havena</h1>")
    st.markdown("<p style='text-align:center; color:#6D28D9; font-weight:bold;'>
