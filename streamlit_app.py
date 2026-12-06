import streamlit as st
import os
import json
import random
import datetime
import re
import urllib.request
import urllib.parse

st.set_page_config(
    page_title="Havena",
    page_icon="💜",
    layout="centered"
)

FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO
if not os.path.exists(FOTO):
    AVATAR = "💜"
ARQ = "havena_memoria.json"

# CSS - TUDO JUNTO
c1 = "<style>"
c2 = ".stApp{background:#000;}"
c3 = "h1{color:#A855F7;}"
c4 = "p{color:white;}"
c5 = "span{color:white;}"
c6 = "div{color:white;}"
c7 = "input{color:white;}"
c8 = "input{background:#1A1A1A;}"
c9 = "button{background:#7C3AED;}"
c10 = "button{color:white;}"
c11 = "div[data-testid='stImage']{"
c12 = "display:flex;}"
c13 = "div[data-testid='stImage']{"
c14 = "justify-content:center;}"
c15 = "img{border-radius:50%;}"
c16 = "img{width:150px;}"
c17 = "img{height:150px;}"
c18 = "img{object-fit:cover;}"
c19 = "img{border:4px solid #A855F7;}"
c20 = "</style>"
css = c1 + c2 + c3 + c4 + c5
css = css + c6 + c7 + c8 + c9 + c10
css = css + c11 + c12 + c13 + c14 + c15
css = css + c16 + c17 + c18 + c19 + c20
st.markdown(css, unsafe_allow_html=True)

if AVATAR != "💜":
    st.image(AVATAR, width=150)

st.markdown("<h1>Havena</h1>", unsafe_allow_html=True)
st.markdown("<p>Memoria pra sempre</p>", unsafe_allow_html=True)

# MEMORIA
def carrega():
    if os.path.exists(ARQ):
        try:
            with open(ARQ, "r") as f:
                d = json.load(f)
                d.setdefault("girias", {})
                d.setdefault("fatos", {})
                d.setdefault("conversas", [])
                d.setdefault("gostos", [])
                d.setdefault("nome_chefe", "Chefe")
                return d
        except:
            pass
    return {
        "girias": {},
        "fatos": {},
        "conversas": [],
        "gostos": [],
        "nome_chefe": "Chefe"
    }

def salva(mem):
    try:
        with open(ARQ, "w") as f:
            json.dump(mem, f, indent=2)
    except:
        pass

if "mem" not in st.session_state:
    st.session_state.mem = carrega()
mem = st.session_state.mem

# GIRIAS
base = {}
base["salve"] = "oi, Chefe! Salve!"
base["e ai"] = "e ai, Chefe!"
base["beleza"] = "beleza, Chefe!"
base["top"] = "top demais, Chefe!"
base["maneiro"] = "maneiro, Chefe!"
base["da hora"] = "da hora, Chefe!"
base["massa"] = "massa, Chefe!"
base["cringe"] = "cringe, Chefe!"
base["foda"] = "foda, Chefe!"
base["pqp"] = "pqp, Chefe!"
base["mano"] = "fala, mano!"
base["vei"] = "fala, vei!"
base["slk"] = "slk, Chefe!"
base["tmj"] = "tmj, Chefe!"
base["vlw"] = "vlw, Chefe!"
base["bora"] = "bora, Chefe!"
base["partiu"] = "partiu, Chefe!"
base["role"] = "role, Chefe!"
base["treta"] = "treta, Chefe!"
base["mo"] = "mo, Chefe!"
base["sinistro"] = "sinistro, Chefe!"
base["zoeira"] = "zoeira, Chefe!"
base["resenha"] = "resenha, Chefe!"
base["papo"] = "papo, Chefe!"
base["trampo"] = "trampo, Chefe!"
base["grana"] = "grana, Chefe!"
base["ranco"] = "ranco, Chefe!"
base["brother"] = "brother, Chefe!"
base["na moral"] = "na moral, Chefe!"
base["de boa"] = "de boa, Chefe!"
base["suave"] = "suave, Chefe!"
base["daora"] = "daora, Chefe!"

for k, v in base.items():
    if k not in mem["girias"]:
        mem["girias"][k] = v

# WIKI
def busca_wiki(q):
    try:
        u1 = "https://pt.wikipedia.org/"
        u2 = "api/rest_v1/page/summary/"
        url = u1 + u2 + urllib.parse.quote(q)
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Havena"}
        )
        with urllib.request.urlopen(req, timeout=5) as r:
            d = json.loads(r.read().decode("utf-8"))
            if d.get("extract"):
                return d["extract"][:500]
    except:
        pass
    return None

def limpa(t):
    t = t.lower()
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()

# PENSA
def pensa(texto, mem):
    t = texto.lower()
    if "meu nome e" in t:
        n1 = texto.split("meu nome e")[-1]
        nome = n1.strip().title()
        nome = nome.replace("?", "")
        nome = nome.replace(".", "")
        mem["nome_chefe"] = nome
        salva(mem)
        a = "Prazer, " + nome + "! "
        b = "Nunca vou esquecer!"
        return a + b
    if "eu gosto de" in t:
        g = texto.split("eu gosto de")[-1].strip()
        if g not in mem["gostos"]:
            mem["gostos"].append(g)
        salva(mem)
        a = "Anotei, Chefe! "
        b = "Voce gosta de " + g + "!"
        return a + b
    if "eu nao gosto de" in t:
        g = texto.split("eu nao gosto de")[-1].strip()
        mem["nao_gosta"] = g
        salva(mem)
        return "Entendi, Chefe! Nunca mais falo!"
    if "to feliz" in t:
        return "Que bom, Chefe! To feliz junto!"
    if "to triste" in t:
        return "Respira, Chefe! To aqui!"
    if "to mal" in t:
        return "Respira, Chefe! To aqui!"
    if "to cansado" in t:
        return "Respira, Chefe! To aqui!"
    nome = mem.get("nome_chefe", "Chefe")
    gostos = mem.get("gostos", [])
    if "o que eu gosto" in t:
        if gostos:
            a = "Voce gosta de "
            b = ", ".join(gostos)
            c = ", " + nome + "!"
            return a + b + c
    if "quem sou eu" in t:
        a = "Voce e meu " + nome + "! "
        b = "Meu Che
