import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json, os

st.set_page_config(page_title="Havena UP", page_icon="💜", layout="centered")

# ===== ESTILO LIMPO - SEM FAVELA - IGUAL WHATSAPP =====
st.markdown("""
<style>
.stApp { background: #E7E5E4; }
h1 { font-size: 26px !important; text-align: center; color: #4A1D6B; }
div[data-testid="stChatMessage"] { border-radius: 18px; padding: 10px 14px; margin: 6px 0; max-width: 90%; }
div[data-testid="stChatMessage"][data-testid*="assistant"] { background: #FFFFFF; }
div[data-testid="stChatMessage"][data-testid*="user"] { background: #DCF8C6; margin-left: auto; }
button { border-radius: 12px !important; }
[data-testid="stFileUploader"] { background: white; border-radius: 14px; padding: 8px; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 💜 Havena UP")
st.markdown("<p style='text-align:center; color:green;'>● Online - Chefe Saulo França - Completa igual Meta</p>", unsafe_allow_html=True)

# ===== CHAVE =====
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

# ===== MEMÓRIA PARA SEMPRE =====
ARQUIVO_MEMORIA = "havena_memoria_para_sempre.json"
def carregar_memoria():
    try:
        if os.path.exists(ARQUIVO_MEMORIA):
            with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
                return json.load(f)
    except:
        pass
    return {"memoria": "Chefe Saulo é patrão, trabalha com vazamento, geofone, caça vazamento.", "livros": "Nenhum livro absorvido ainda.", "conversas": []}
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
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP completa!\n\n📸 Manda foto do vazamento que eu diagnostico\n🔍 Busco a solução na internet + nos livros\n💡 Explico fácil para o cliente entender\n📚 Manda foto da capa que eu absorvo o livro\n📋 Relatório e chamado no seu modelo\n🧠 Aprendo sozinha e salvo para sempre\n\nPode mandar, chefe!"}]
    st.session_state.carregado = True

# ===== BATE-PAPO LIMPO - PRIORIDADE =====
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=320)

# ===== BUSCA NA INTERNET =====
def buscar_na_internet(pergunta):
    try:
        q = urllib.parse.quote(pergunta)
        url = f"https://api.duckduckgo.com/?q={q}&format=json&no_html=1&skip_disambig=1"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=6) as r:
            dados = json.loads(r.read().decode())
            texto = dados.get("AbstractText", "") or ""
            if texto:
                return texto[:2000]
            rel = dados.get("RelatedTopics", [])
            if rel:
                return str(rel[0].get("Text", ""))[:2000]
    except:
        pass
    return ""

# ===== MODELOS FIXOS - NUNCA MUDAR =====
MODELO_RELATORIO = """
RELATÓRIO HIDRÁULICO - CAÇA VAZAMENTO
Técnico: Saulo França
Cliente: [NOME]
Endereço: [ENDEREÇO]
Data: [DATA]
Serviço: Caça Vazamento / Detecção com Geofone
1. MOTIVO DO CHAMADO: [Descrever]
2. EQUIPAMENTO UTILIZADO: Geofone
3. DIAGNÓSTICO: [O que foi encontrado]
4. SERVIÇO EXECUTADO: [O que foi feito]
5. RESULTADO: [Vazamento localizado / resolvido]
6. RECOMENDAÇÃO: [O que cliente deve fazer]
7. OBSERVAÇÃO: [Se tiver]
Assinatura: Saulo França - Caça Vazamento
"""
MODELO_CHAMADO = """
CHAMADO TÉCNICO - CAÇA VAZAMENTO
Nº Chamado: [NÚMERO]
Cliente: [NOME]
Endereço: [ENDEREÇO]
Telefone: [TELEFONE]
Data / Hora: [DATA]
Técnico: Saulo França
1. MOTIVO DO CHAMADO: [Cliente relatou...]
2. CHEGADA NO LOCAL: [O que foi visto]
3. DIAGNÓSTICO: [O que foi encontrado com geofone]
4. SERVIÇO REALIZADO: [O que foi feito]
5. STATUS: [Resolvido / Aguardando]
6. PRÓXIMO PASSO: [O que falta]
Assinatura: Saulo França
"""

# ===== CÉREBRO DA HAVENA =====
def perguntar_havena(texto_chefe, imagem=None, tipo="texto"):
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    info_internet = buscar_na_internet(texto_chefe)
    if info_internet:
        st.session_state.memoria_evolutiva += f"\n[APRENDI] {texto_chefe[:100]} | {info_internet[:500]}"
    historico = "\n".join([f"{m['role']}: {m['content'][:300]}" for m in st.session_state.messages[-50:]])
    if tipo == "livro":
        prompt_extra = "ISSO É FOTO DE CAPA DE LIVRO. Leia título e autor, absorva resumo, capítulos, técnicas. No final diga: 'Chefe, absorvi o livro [NOME] e salvei para sempre, chefe!' Se não ler, fale a verdade."
    elif tipo == "diagnostico":
        prompt_extra = """
        ISSO É FOTO DE DIAGNÓSTICO - VAZAMENTO / OBRA / TUBULAÇÃO.
        FAÇA SEMPRE NESTA ORDEM:
        1. DIAGNÓSTICO: Fale só o que VÊ de verdade na foto.
        2. Se não ver direito, fale a verdade: 'Chefe, tira outra
