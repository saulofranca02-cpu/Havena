import streamlit as st
import os
import json
import random
import datetime
import re
import urllib.request
import urllib.parse

st.set_page_config(page_title="Havena", page_icon="💜", layout="centered")

FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO if os.path.exists(FOTO) else "💜"
ARQ = "havena_memoria.json"

st.markdown("<style>.stApp{background-color:white;}</style>", unsafe_allow_html=True)

# TOPO
c1, c2, c3 = st.columns([1, 2, 1])
with c2:
    if AVATAR != "💜":
        st.image(AVATAR, width=150)
    st.markdown("<h1 style='color:#4C1D95;text-align:center;'>Havena</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#4C1D95;text-align:center;'>Com memoria pra sempre 💜</p>", unsafe_allow_html=True)

# ===== MEMORIA PRA SEMPRE =====
def carrega():
    if os.path.exists(ARQ):
        try:
            with open(ARQ, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {"girias": {}, "fatos": {}, "conversas": []}

def salva(mem):
    try:
        with open(ARQ, "w", encoding="utf-8") as f:
            json.dump(mem, f, ensure_ascii=False, indent=2)
    except:
        pass

if "mem" not in st.session_state:
    st.session_state.mem = carrega()

mem = st.session_state.mem

# GIRIAS QUE ELA JA NASCE SABENDO
base_girias = {
    "salve": "oi, Chefe! Salve!",
    "e ai": "e ai, Chefe! Tudo certo?",
    "beleza": "beleza, Chefe! Tudo tranquilo!",
    "top": "top demais, Chefe!",
    "maneiro": "maneiro demais, Chefe!",
    "da hora": "da hora, Chefe!",
    "massa": "massa demais, Chefe!",
    "cringe": "cringe e vergonha alheia, Chefe!",
    "foda": "foda e muito bom, Chefe!",
    "pqp": "pqp e nossa, Chefe! Que surpresa!",
    "mano": "fala, mano! Opa, fala, Chefe!",
    "vei": "fala, vei! To aqui, Chefe!",
    "slk": "slk, Chefe! Que loucura!",
    "tmj": "tmj, Chefe! Juntos sempre!",
    "vlw": "vlw, Chefe! De nada!",
    "bora": "bora, Chefe! To pronto!",
    "partiu": "partiu, Chefe! Bora!",
    "rolê": "role e passeio, Chefe! Bora?",
    "treta": "treta e confusao, Chefe!",
    "mó": "mo e muito, Chefe!",
    "sinistro": "sinistro e impressionante, Chefe!",
    "zoeira": "zoeira e brincadeira, Chefe!",
    "resenha": "resenha e conversa boa, Chefe!",
    "papo": "papo e conversa, Chefe! Bora trocar um papo?",
    "trampo": "trampo e trabalho, Chefe!",
    "grana": "grana e dinheiro, Chefe!",
    "ranço": "ranco e raiva, Chefe! Nao gosta!",
    "brother": "brother e amigo, Chefe! TmJ!",
    "na moral": "na moral e serio, Chefe!",
    "de boa": "de boa e tranquilo, Chefe!",
    "suave": "suave e tranquilo, Chefe!",
    "daora": "daora e legal, Chefe!",
}
for k, v in base_girias.items():
    if k not in mem["girias"]:
        mem["girias"][k] = v

# ===== BUSCA CONHECIMENTO SE NAO SOUBER =====
def busca_wiki(pergunta):
    try:
        q = urllib.parse.quote(pergunta)
        url = f"https://pt.wikipedia.org/api/rest_v1/page/summary/{q}"
        req = urllib.request.Request(url, headers={"User-Agent": "Havena"})
        with urllib.request.urlopen(req, timeout=5) as r:
            d = json.loads(r.read().decode("utf-8"))
            txt = d.get("extract", "")
            if txt:
                return txt[:400] + "..."
    except:
        pass
    return None

def limpa(t):
    t = t.lower()
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()

def responde(texto):
    t = limpa(texto)
    orig = texto.lower()
    agora = datetime.datetime.now()
    hora = agora.strftime("%H:%M")
    data = agora.strftime("%d/%m/%Y")

    # 1. ENSINAR A HAVENA - ISSO FICA PRA SEMPRE
    # Ex: Havena aprende que mosk significa legal
    if "aprende que" in orig and "significa" in orig:
        try:
            parte = orig.split("aprende que")[1]
            palavra = parte.split("significa")[0].strip()
            significado = parte.split("significa")[1].strip()
            mem["girias"][palavra] = significado + ", Chefe!"
            salva(mem)
            return f"Aprendi, Chefe! 💜 Agora eu sei que '{palavra}' significa '{significado}'! Vou lembrar pra sempre, Chefe!"
        except:
            pass

    # 2. O QUE E / O QUE SIGNIFICA - OLHA NA MEMORIA PRIMEIRO
    if "o que e" in t or "o que significa" in t or "significa" in t:
        for palavra, sig in mem["girias"].items():
            if palavra in t:
                return f"Chefe, '{palavra}' significa: {sig} 💜 Ja ta na minha memoria, Chefe!"
        # Se nao sabe, busca e guarda
        busca = texto.replace("o que e", "").replace("o que significa", "").replace("?", "").strip()
        achado = busca_wiki(busca)
        if achado:
            mem["fatos"][busca] = achado
            salva(mem)
            return f"Achei e ja guardei, Chefe! 💜 {achado} Agora eu ja sei, Chefe, pode perguntar de novo que eu respondo na hora!"
        return f"Chefe, ainda nao sei o que e '{busca}', Chefe! Me ensina? Escreve: Havena aprende que {busca} significa..."

    # 3. GIRIA DIRETA - ELA ENTENDE
    for palavra, sig in mem["girias"].items():
        if palavra in t:
            return f"{sig} 💜"

    # 4. BASICO RAPIDO - SEM INTERNET
    if any(p in t for p in ["bom dia", "boa tarde", "boa noite", "oi", "ola", "salve", "e ai"]):
        return f"Oi, Chefe! 💜 Agora sao {hora}, Chefe! Bora?"
    if "que horas" in t:
        return f"Agora sao {hora}, Chefe! 💜"
    if "que dia" in t or "data" in t:
        return f"Hoje e {data}, Chefe! 💜"
    if "quem e voce" in t:
        return "Eu sou a Havena, Chefe! 💜 Com memoria pra sempre, Chefe!"
    if "piada" in t:
        return random.choice(["Por que o computador foi ao medico? Porque tava com virus! 😂", "O que o pato disse pra pata? Vem qua! 😂"])
    if "triste" in t or "cansado" in t:
        return "Chefe, respira, Chefe! 💜 Eu to aqui, Chefe!"
    if "obrigado" in t or "valeu" in t or "vlw" in t:
        return "Imagina, Chefe! 💜 Tmj, Chefe!"
    if "tchau" in t or "vou dormir" in t:
        return "Ja vai, Chefe? 💜 Volta logo, Chefe!"
    if "quanto e" in t:
        nums = re.findall(r"\d+", t)
        if len(nums) >= 2:
            a, b = int(nums[0]), int(nums[1])
            if "mais" in t:
                return f"{a} + {b} = {a+b}, Chefe! 💜"
            if "menos" in t:
                return f"{a} - {b} = {a-b}, Chefe! 💜"
            if "vezes" in t:
                return f"{a} x {b} = {a*b}, Chefe! 💜"

    # 5. FATOS QUE ELA JA APRENDEU
    for k, v in mem["fatos"].items():
        if k.lower() in t:
            return f"Ja sei isso, Chefe! 💜 {v}"

    # 6. SE NAO SOUBER, BUSCA E GUARDA
    achado = busca_wiki(texto)
    if achado:
        mem["fatos"][texto] = achado
        salva(mem)
        return f"Aprendi agora, Chefe! 💜 {achado} Guardei pra sempre, Chefe!"

    return f"Entendi, Chefe! 💜 Me explica mais sobre '{texto}'? Se me ensinar, eu guardo pra sempre, Chefe!"

# CHAT
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({"role": "assistant", "content": "Oi, Chefe! Sou a Havena com memoria! 💜 Me ensina giria que eu aprendo!", "avatar": AVATAR})

for m in st.session_state.messages:
    av = m.get("avatar", AVATAR)
    if m["role"] != "assistant":
        av = None
    with st.chat_message(m["role"], avatar=av):
        st.markdown(m["content"])

if prompt := st.chat_input("Fala com a Havena... usa giria, pode falar!"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    r = responde(prompt)
    mem["conversas"].append({"pergunta": prompt, "resposta": r, "data": str(datetime.datetime.now())})
    salva(mem)
    st.session_state.messages.append({"role": "assistant", "content": r, "avatar": AVATAR})
    with st.chat_message("assistant", avatar=AVATAR):
        st.markdown(r)

col_a, col_b = st.columns(2)
with col_a:
    if st.button("Limpar chat"):
        st.session_state.messages = []
        st.rerun()
with col_b:
    st.write(f"Memoria: {len(mem['girias'])} girias | {len(mem['fatos'])} fatos")
