import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json, os, hashlib
st.set_page_config(page_title="Havena", page_icon="💜", layout="centered")
st.markdown('<style>.stApp{background:#E9D5FF !important} header{visibility:hidden !important} footer{visibility:hidden !important} .block-container{padding-top:10px !important;padding-bottom:10px !important;max-width:700px !important} h1{font-size:20px !important;text-align:center !important;color:#4A1D6B !important;margin:0 !important} div[data-testid="stChatMessage"]{background:#FFFFFF !important;border:none !important;border-radius:10px !important;padding:10px 12px !important} div[data-testid="stChatMessage"] p{color:#111111 !important;font-size:16px !important} div[data-testid="stPopover"] button{background:#FFFFFF !important;color:#4A1D6B !important;border:1px solid #D8B4FE !important;border-radius:50% !important;width:44px !important;height:44px !important;font-size:24px !important} div[data-testid="stChatInput"]{background:#E9D5FF !important} div[data-testid="stChatInput"] textarea{background:#FFFFFF !important;color:#111111 !important}</style>', unsafe_allow_html=True)
st.markdown("# 💜 Havena")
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
ARQ = "havena_memoria_para_sempre.json"
def carregar():
    try:
        if os.path.exists(ARQ):
            with open(ARQ, "r", encoding="utf-8") as f:
                return json.load(f)
    except:
        pass
    return {"memoria": "Chefe Saulo, caca vazamento, geofone.", "livros": "Nenhum livro ainda.", "conversas": []}
def salvar():
    try:
        dados = {"memoria": st.session_state.memoria, "livros": st.session_state.livros, "conversas": st.session_state.messages[-100:]}
        for m in dados["conversas"]:
            m.pop("image", None)
        with open(ARQ, "w", encoding="utf-8") as f:
            json.dump(dados, f, ensure_ascii=False)
    except:
        pass
if "carregado" not in st.session_state:
    d = carregar()
    st.session_state.memoria = d.get("memoria", "")
    st.session_state.livros = d.get("livros", "Nenhum livro ainda.")
    st.session_state.messages = d.get("conversas", [])
    st.session_state.ultima_foto = ""
    if not st.session_state.messages:
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Manda foto ou fala comigo, chefe!"}]
    st.session_state.carregado = True
if "ultima_foto" not in st.session_state:
    st.session_state.ultima_foto = ""
try:
    AVATAR = "havena.png" if os.path.exists("havena.png") else "💜"
except:
    AVATAR = "💜"
for msg in st.session_state.messages:
    av = AVATAR if msg["role"] == "assistant" else "🧑"
    with st.chat_message(msg["role"], avatar=av):
        st.markdown(msg["content"])
        if "image" in msg:
            try:
                st.image(msg["image"], width=320)
            except:
                pass
def buscar(pergunta):
    try:
        q = urllib.parse.quote(pergunta)
        url = "https://api.duckduckgo.com/?q=" + q + "&format=json&no_html=1&skip_disambig=1"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=4) as r:
            dados = json.loads(r.read().decode())
            t = dados.get("AbstractText", "") or ""
            if t:
                return t[:1200]
            rel = dados.get("RelatedTopics", [])
            if rel:
                return str(rel[0].get("Text", ""))[:1200]
    except:
        pass
    return ""
def rapida(texto):
    t = texto.lower().strip()
    if t in ["bom dia", "boa tarde", "boa noite", "oi", "ola", "opa", "havena", "bom dia havena", "oi havena"]:
        return "Bom dia, Chefe! O que o senhor precisa hoje, chefe?"
    if t in ["obrigado", "valeu"]:
        return "Por nada, Chefe! Precisando, e so chamar, chefe!"
    return None
def perguntar(texto_chefe, imagem=None, tipo="texto"):
    r = rapida(texto_chefe) if tipo == "texto" else None
    if r:
        return r
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    info = ""
    if any(p in texto_chefe.lower() for p in ["como", "onde", "quanto", "vazamento", "geofone", "relatorio", "chamado", "livro"]):
        info = buscar(texto_chefe)
    hist = " | ".join([m["role"] + ": " + m["content"][:200] for m in st.session_state.messages[-6:]])
    if tipo == "livro":
        extra = "Foto de capa de livro. Explique completo: titulo, autor, resumo, capitulos, tecnicas passo a passo. No final diga que absorveu e salvou."
    elif tipo == "diagnostico":
        extra = "Foto de diagnostico. Diga o que VE de verdade, sem inventar. De a solucao passo a passo. Se nao ver, peca outra foto mais perto. No final pergunte se quer relatorio."
    else:
        extra = "Responda completo e direto, passo a passo, sem resumir demais. Use livros e memoria. Se nao souber, fale a verdade. Para relatorio use modelo: Tecnico Saulo Franca, Cliente, Endereco, Data, Motivo, Diagnostico, Servico, Resultado, Recomendacao."
    prompt = "Voce e Havena, maquina do Chefe Saulo Franca. " + extra + " LIVROS: " + st.session_state.livros[:2000] + " MEMORIA: " + st.session_state.memoria[-2000:] + " HIST: " + hist + " INTERNET: " + info + " CHEFE: " + texto_chefe
    for nome in modelos:
        try:
            model = genai.GenerativeModel(nome)
            resp = model.generate_content([prompt, imagem]) if imagem is not None else model.generate_content(prompt)
            if resp.text:
                if tipo == "livro":
                    st.session_state.livros += " --- " + resp.text[:3000]
                if tipo == "diagnostico":
                    st.session_state.memoria += " [DIAG] " + resp.text[:800]
                salvar()
                return resp.text
        except:
            time.sleep(2)
            continue
    return "Chefe, o Google lotou por 1 minutinho, chefe. Espera e manda de novo, chefe!"
with st.popover("＋", use_container_width=False):
    st.write("Mandar foto")
    foto = st.file_uploader("Foto", type=["png", "jpg", "jpeg"], label_visibility="collapsed", key="foto_havena")
    tipo_foto = st.radio("Essa foto e:", ["🔍 Diagnóstico", "📚 Livro"], label_visibility="collapsed", key="tipo_foto")
    audio = st.audio_input("Audio", label_visibility="collapsed", key="audio_havena")
    if st.button("Limpar conversa"):
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Limpei, chefe!"}]
        st.session_state.ultima_foto = ""
        salvar()
        st.rerun()
if foto is not None:
    try:
        dados_foto = foto.getvalue()
        hash_foto = hashlib.md5(dados_foto).hexdigest()
        if hash_foto != st.session_state.ultima_foto:
            st.session_state.ultima_foto = hash_foto
            img = Image.open(foto)
            img.thumbnail((1024, 1024))
            eh_livro = "Livro" in tipo_foto
            st.session_state.messages.append({"role": "user", "content": "📸 Chefe mandou foto.", "image": foto})
            if chave_ok:
                if eh_livro:
                    resp = perguntar("Foto do Chefe, absorva o livro.", imagem=img, tipo="livro")
                else:
                    resp = perguntar("Foto do Chefe para diagnostico.", imagem=img, tipo="diagnostico")
                st.session_state.messages.append({"role": "assistant", "content": resp})
                salvar()
            st.rerun()
    except Exception as e:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, essa foto deu erro, chefe. Manda de novo, chefe!"
