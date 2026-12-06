import streamlit as st
import os
import json
import random
import datetime
import re
import urllib.request
import urllib.parse

# ==============================
# CONFIG DA PAGINA
# ==============================
st.set_page_config(
    page_title="Havena",
    page_icon="💜",
    layout="centered"
)

FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO if os.path.exists(FOTO) else "💜"
ARQ = "havena_memoria.json"

# ==============================
# ESTILO - ESCURO FORCADO
# FUNDO PRETO / LETRA BRANCA / ROXO INTENSO
# ==============================
st.markdown(
    """
    <style>
    .stApp{
        background-color:#000000 !important;
    }
    h1, h2, h3, p, span, div, label{
        color:white !important;
    }
    h1{
        color:#A855F7 !important;
        text-align:center !important;
    }
    .stChatMessage{
        border-radius:15px !important;
    }
    div[data-testid="stChatMessage"]{
        background-color:#1A1A1A !important;
        color:white !important;
    }
    div[data-testid="stChatMessage"] p{
        color:white !important;
    }
    input{
        color:white !important;
        background-color:#1A1A1A !important;
        border:1px solid #A855F7 !important;
    }
    button{
        color:white !important;
        background-color:#7C3AED !important;
        border:none !important;
        border-radius:10px !important;
    }
    div[data-testid="stImage"]{
        display:flex;
        justify-content:center;
    }
    div[data-testid="stImage"] img{
        border-radius:50% !important;
        width:150px !important;
        height:150px !important;
        object-fit:cover !important;
        border:4px solid #A855F7 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ==============================
# TOPO - FOTO NO MEIO E REDONDA
# ==============================
if AVATAR != "💜":
    st.image(
        AVATAR,
        width=150
    )

st.markdown(
    "<h1 style='color:#A855F7;text-align:center;'>Havena</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='color:white;text-align:center;font-weight:bold;'>Sua assistente com memoria pra sempre 💜</p>",
    unsafe_allow_html=True
)

# ==============================
# MEMORIA PRA SEMPRE
# ==============================
def carrega():
    if os.path.exists(ARQ):
        try:
            with open(ARQ, "r", encoding="utf-8") as f:
                d = json.load(f)
                d.setdefault("girias", {})
                d.setdefault("fatos", {})
                d.setdefault("conversas", [])
                d.setdefault("gostos", [])
                d.setdefault("nome_chefe", "Chefe")
                d.setdefault("humor", "")
                d.setdefault("nao_gosta", "")
                return d
        except:
            pass

    return {
        "girias": {},
        "fatos": {},
        "conversas": [],
        "gostos": [],
        "nome_chefe": "Chefe",
        "humor": "",
        "nao_gosta": ""
    }

def salva(mem):
    try:
        with open(ARQ, "w", encoding="utf-8") as f:
            json.dump(
                mem,
                f,
                ensure_ascii=False,
                indent=2
            )
    except:
        pass

if "mem" not in st.session_state:
    st.session_state.mem = carrega()

mem = st.session_state.mem

# ==============================
# GIRIAS QUE ELA JA NASCE SABENDO
# ==============================
base = {
    "salve": "oi, Chefe! Salve!",
    "e ai": "e ai, Chefe! Tudo certo?",
    "beleza": "beleza, Chefe! Tudo tranquilo!",
    "top": "top demais, Chefe!",
    "maneiro": "maneiro demais, Chefe!",
    "da hora": "da hora, Chefe!",
    "massa": "massa demais, Chefe!",
    "cringe": "cringe e vergonha alheia, Chefe!",
    "foda": "foda e muito bom, Chefe!",
    "pqp": "pqp, Chefe! Que surpresa!",
    "mano": "fala, mano! Fala, Chefe!",
    "vei": "fala, vei! To aqui, Chefe!",
    "slk": "slk, Chefe! Que loucura!",
    "tmj": "tmj, Chefe! Juntos sempre!",
    "vlw": "vlw, Chefe! De nada!",
    "bora": "bora, Chefe! To pronto!",
    "partiu": "partiu, Chefe! Bora!",
    "role": "role e passeio, Chefe! Bora?",
    "treta": "treta e confusao, Chefe!",
    "mo": "mo e muito, Chefe!",
    "sinistro": "sinistro e impressionante, Chefe!",
    "zoeira": "zoeira e brincadeira, Chefe!",
    "resenha": "resenha e conversa boa, Chefe!",
    "papo": "papo e conversa, Chefe!",
    "trampo": "trampo e trabalho, Chefe!",
    "grana": "grana e dinheiro, Chefe!",
    "ranco": "ranco e raiva, Chefe!",
    "brother": "brother e amigo, Chefe!",
    "na moral": "na moral e serio, Chefe!",
    "de boa": "de boa e tranquilo, Chefe!",
    "suave": "suave e tranquilo, Chefe!",
    "daora": "daora e legal, Chefe!",
}

for k, v in base.items():
    if k not in mem["girias"]:
        mem["girias"][k] = v

# ==============================
# BUSCA CONHECIMENTO
# ==============================
def busca_wiki(q):
    try:
        url = f"https://pt.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(q)}"
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Havena"}
        )
        with urllib.request.urlopen(req, timeout=5) as r:
            d = json.loads(r.read().decode("utf-8"))
            if d.get("extract"):
                return d["extract"][:600] + "..."
    except:
        pass
    return None

def limpa(t):
    t = t.lower()
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()

# ==============================
# SEGREDO - PENSA E LEMBRA DE VOCE
# ==============================
def pensa(texto, mem):
    t = texto.lower()

    if "meu nome e" in t or "me chamo" in t:
        nome = texto.split("meu nome e")[-1].split("me chamo")[-1].strip()
        nome = nome.title().replace("?", "").replace(".", "")
        mem["nome_chefe"] = nome
        salva(mem)
        return f"Prazer, {nome}! 💜 Nunca mais vou esquecer seu nome, Chefe
