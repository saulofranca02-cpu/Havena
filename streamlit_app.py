import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json, os
st.set_page_config(page_title="Havena UP", page_icon="💜", layout="centered")
st.markdown('<style>.stApp{background:#F0F2F5 !important} h1,p,span,label,div{color:#111111 !important} div[data-testid="stChatMessage"]{background:#FFFFFF !important;border:1px solid #CCCCCC !important;border-radius:12px !important;padding:12px !important} div[data-testid="stChatMessage"] p{color:#000000 !important;font-size:16px !important} button{background:#4A1D6B !important;color:white !important;border-radius:12px !important}</style>', unsafe_allow_html=True)
st.markdown("# 💜 Havena UP")
st.markdown("<p style='text-align:center; color:green;'>● Online - Chefe Saulo França</p>", unsafe_allow_html=True)
chave = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        chave = st.secrets["GEMINI_API_KEY"]
    elif "GEMINI_KEY" in st.secrets:
        chave = st.secrets["GEMINI_KEY"]
except:
    chave = None
chave_ok = False
if chave:
    try:
        genai.configure(api_key=chave)
        chave_ok = True
    except:
        pass
ARQUIVO_MEMORIA = "havena_memoria_para_sempre.json"
def carregar_memoria():
    try:
        if os.path.exists(ARQUIVO_MEMORIA):
            with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
                return json.load(f)
    except:
        pass
    return {"memoria": "Chefe Saulo e patrao, trabalha com vazamento, geofone, caca vazamento.", "livros": "Nenhum livro absorvido ainda.", "conversas": []}
def salvar_memoria():
    try:
        dados = {"memoria": st.session_state.memoria_evolutiva, "livros": st.session_state.livros, "conversas": st.session_state.messages[-100:]}
        for m in dados["conversas"]:
            if "image" in m:
                m.pop("image", None)
        with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
    except:
        pass
if "carregado" not in st.session_state:
    d = carregar_memoria()
    st.session_state.memoria_evolutiva = d.get("memoria", "")
    st.session_state.livros = d.get("livros", "Nenhum livro absorvido ainda.")
    st.session_state.messages = d.get("conversas", [])
    if not st.session_state.messages:
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP! Manda foto do vazamento que eu diagnostico completo, chefe! Sem resumir, chefe! Ou manda foto da capa do livro que eu absorvo completo, chefe!"}]
    st.session_state.carregado = True
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=320)
def buscar_na_internet(pergunta):
    try:
        q = urllib.parse.quote(pergunta)
        url = "https://api.duckduckgo.com/?q=" + q + "&format=json&no_html=1&skip_disambig=1"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=6) as r:
            dados = json.loads(r.read().decode())
            texto = dados.get("AbstractText", "") or ""
            if texto:
                return texto[:3000]
            rel = dados.get("RelatedTopics", [])
            if rel:
                return str(rel[0].get("Text", ""))[:3000]
    except:
        pass
    return ""
MODELO_RELATORIO = "RELATORIO HIDRAULICO - CACA VAZAMENTO | Tecnico: Saulo Franca | Cliente: [NOME] | Endereco: [ENDERECO] | Data: [DATA] | 1. MOTIVO: [Descrever completo] | 2. EQUIPAMENTO: Geofone | 3.
