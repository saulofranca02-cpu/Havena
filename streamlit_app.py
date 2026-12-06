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

st.markdown(
    "<style>.stApp{background-color:white;}</style>",
    unsafe_allow_html=True
)

# ==============================
# TOPO - FOTO + NOME
# ==============================
c1, c2, c3 = st.columns([1, 2, 1])

with c2:
    if AVATAR != "💜":
        st.image(
            AVATAR,
            width=150
        )

    st.markdown(
        "<h1 style='color:#4C1D95;text-align:center;'>Havena</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='color:#4C1D95;text-align:center;font-weight:bold;'>Sua assistente com memoria pra sempre 💜</p>",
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
        return f"Prazer, {nome}! 💜 Nunca mais vou esquecer seu nome, Chefe!"

    if "eu gosto de" in t:
        g = texto.split("eu gosto de")[-1].strip()
        if g not in mem["gostos"]:
            mem["gostos"].append(g)
        salva(mem)
        return f"Anotei, Chefe! 💜 Voce gosta de {g}! Vou lembrar pra sempre!"

    if "eu nao gosto de" in t:
        mem["nao_gosta"] = texto.split("eu nao gosto de")[-1].strip()
        salva(mem)
        return "Entendi, Chefe! 💜 Voce nao gosta disso, nunca mais vou falar!"

    if "to feliz" in t or "to animado" in t:
        mem["humor"] = "feliz"
        salva(mem)
        return "Que bom, Chefe! 💜 To feliz junto! Bora fazer algo legal?"

    if "to triste" in t or "to mal" in t or "to cansado" in t or "to chateado" in t:
        mem["humor"] = "triste"
        salva(mem)
        return "Chefe, respira, Chefe! 💜 Eu to aqui! Quer desabafar? Vou cuidar de voce hoje."

    nome = mem.get("nome_chefe", "Chefe")
    gostos = mem.get("gostos", [])

    if "o que eu gosto" in t and gostos:
        return f"Voce me disse que gosta de {', '.join(gostos)}, {nome}! 💜 Lembrei, Chefe!"

    if "quem sou eu" in t or "qual meu nome" in t:
        return f"Voce e meu {nome}, Chefe! 💜 Meu Chefe favorito! Como eu ia esquecer?"

    return None

# ==============================
# CEREBRO PRINCIPAL
# ==============================
def responde(texto):
    p = pensa(texto, mem)
    if p:
        return p

    t = limpa(texto)
    orig = texto.lower()
    agora = datetime.datetime.now()
    hora = agora.strftime("%H:%M")
    data = agora.strftime("%d/%m/%Y")
    nome = mem.get("nome_chefe", "Chefe")

    # 1. ENSINAR GIRIA - FICA PRA SEMPRE
    if
