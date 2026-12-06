import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json, os
st.set_page_config(page_title="Havena", page_icon="💜", layout="centered")
st.markdown('<style>.stApp{background:#ECE5DD !important} header{visibility:hidden !important} footer{visibility:hidden !important} .block-container{padding-top:10px !important;padding-bottom:10px !important;max-width:700px !important} h1{font-size:20px !important;text-align:center !important;color:#111111 !important;margin:0 !important} div[data-testid="stChatMessage"]{background:#FFFFFF !important;border:none !important;box-shadow:0 1px 2px rgba(0,0,0,0.15) !important;border-radius:10px !important;padding:10px 12px !important} div[data-testid="stChatMessage"] p{color:#111111 !important;font-size:16px !important} [data-testid="stChatInput"] textarea{color:#111111 !important;background:#FFFFFF !important} button{color:#111111 !important}</style>', unsafe_allow_html=True)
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
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Manda foto ou fala comigo, chefe!"}]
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
        with urllib.request.urlopen(req, timeout=4) as r:
            dados = json.loads(r.read().decode())
            texto = dados.get("AbstractText", "") or ""
            if texto:
                return texto[:1500]
            rel = dados.get("RelatedTopics", [])
            if rel:
                return str(rel[0].get("Text", ""))[:1500]
    except:
        pass
    return ""
MODELO_RELATORIO = "RELATORIO HIDRAULICO - CACA VAZAMENTO | Tecnico: Saulo Franca | Cliente: [NOME] | Endereco: [ENDERECO] | Data: [DATA] | 1. MOTIVO | 2. EQUIPAMENTO: Geofone | 3. DIAGNOSTICO | 4. SERVICO | 5. RESULTADO | 6. RECOMENDACAO | Assinatura: Saulo Franca"
MODELO_CHAMADO = "CHAMADO TECNICO - CACA VAZAMENTO | Cliente: [NOME] | Endereco: [ENDERECO] | Telefone: [TELEFONE] | Data: [DATA] | Tecnico: Saulo Franca | 1. MOTIVO | 2. DIAGNOSTICO | 3. SERVICO | 4. STATUS | Assinatura: Saulo Franca"
def resposta_rapida(texto_chefe):
    t = texto_chefe.lower().strip()
    if t in ["bom dia", "boa tarde", "boa noite", "oi", "ola", "opa", "havena", "e ai", "bom dia havena", "oi havena"]:
        return "Bom dia, Chefe! 💜 O que o senhor precisa hoje, chefe?"
    if t in ["obrigado", "valeu", "obrigado havena", "valeu havena"]:
        return "Por nada, Chefe! 💜 Precisando, é só chamar, chefe!"
    if t in ["tudo bem?", "como vai?", "tudo bem havena?"]:
        return "Tudo bem, Chefe! 💜 E o senhor, chefe?"
    return None
def perguntar_havena(texto_chefe, imagem=None, tipo="texto"):
    rapida = resposta_rapida(texto_chefe) if tipo == "texto" else None
    if rapida:
        return rapida
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    precisa_internet = any(p in texto_chefe.lower() for p in ["como", "onde", "quanto", "por que", "porque", "vazamento", "geofone", "encanamento", "livro", "relatorio", "chamado"])
    info_internet = buscar_na_internet(texto_chefe) if precisa_internet else ""
    if info_internet:
        st.session_state.memoria_evolutiva += " [APRENDI] " + texto_chefe[:80] + " | " + info_internet[:400]
    historico = " | ".join([m["role"] + ": " + m["content"][:200] for m in st.session_state.messages[-6:]])
    if tipo == "livro":
        prompt_extra = "ISSO E FOTO DE CAPA DE LIVRO. Explique o livro COMPLETO: titulo, autor, resumo, capitulos, tecnicas passo a passo. Sem resumir demais, mas sem enrolar. No final: Chefe, absorvi o livro e salvei para sempre, chefe!"
    elif tipo == "diagnostico":
        prompt_extra = "ISSO E FOTO DE DIAGNOSTICO. Responda COMPLETO mas DIRETO: 1. DIAGNOSTICO: O que VE de verdade. 2. Se nao ver, fale: Chefe, tira outra mais perto, chefe. 3. SOLUCAO: Passo a passo direto. 4. CITE: Chefe, no livro fala assim... ou Chefe, aprendi na internet que... 5. PARA O CLIENTE: Explica facil. NUNCA invente. No final: Chefe, quer que eu faca o relatorio, chefe?"
    else:
        prompt_extra = "Responda COMPLETO e DIRETO, sem resumir demais e sem enrolar. Passo a passo, exemplo pratico. Busca nos LIVROS + MEMORIA, depois INTERNET. Cite: Chefe, no livro fala assim... Se nao souber, fale a verdade. RELATORIOS: RELATORIO: " + MODELO_RELATORIO + " CHAMADO: " + MODELO_CHAMADO + " Se faltar info, pergunte. NUNCA invente."
    prompt = "Voce e Havena UP, maquina do CHEFE Saulo Franca. Seja RAPIDA e COMPLETA. Nao resuma demais, mas nao enrole. " + prompt_extra + " LIVROS: " + st.session_state.livros[:2000] + " MEMORIA: " + st.session_state.memoria_evolutiva[-2000:] + " HISTORICO: " + historico + " INTERNET: " + (info_internet if info_internet else "NADA") + " CHEFE disse: " + texto_chefe + " Responda:"
    for nome in modelos:
        try:
            model = genai.GenerativeModel(nome)
            resp = model.generate_content([prompt, imagem]) if imagem is not None else model.generate_content(prompt)
            if resp.text:
                if tipo == "livro":
                    st.session_state.livros += " --- LIVRO --- " + resp.text[:3000]
                if tipo == "diagnostico":
                    st.session_state.memoria_evolutiva += " [DIAGNOSTICO] " + resp.text[:800]
                salvar_memoria()
                return resp.text
        except:
            time.sleep(2)
            continue
    return "Chefe, o Google lotou por 1 minutinho, chefe. Espera 1 minutinho e manda de novo, chefe! 💜"
with st.popover("＋", use_container_width=False):
    st.write("Mandar foto")
    foto = st.file_uploader("Foto", type=["png","jpg","jpeg"], label_visibility="collapsed")
    tipo_foto = st.radio("Essa foto e:", ["🔍 Diagnóstico", "📚 Livro"], label_visibility="collapsed")
    audio = st.audio_input("Audio", label_visibility="collapsed")
    if st.button("Limpar conversa"):
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Limpei, chefe!"}]
        salvar_memoria()
        st.rerun()
if foto:
    img = Image.open(foto)
    eh_livro = "Livro" in tipo_foto
    st.session_state.messages.append({"role": "user", "content": "📸 Chefe mandou foto.", "image": foto})
    if chave_ok:
        if eh_livro:
            resp = perguntar_havena("Foto do Chefe. Se for capa de livro, absorva e salve para sempre.", imagem=img, tipo="livro")
        else:
            resp = perguntar_havena("Foto do Chefe para diagnostico.", imagem=img, tipo="diagnostico")
        st.session_state.messages.append({"role": "assistant", "content": resp})
        salvar_memoria()
    st.rerun()
if audio:
    st.session_state.messages.append({"role": "user", "content": "🎤 Audio do Chefe"})
    st.session_state.messages.append({"role": "assistant", "content": "Ouvi, Chefe! Me fala por texto o que era o audio que eu ja respondo, chefe! 💜"})
    salvar_memoria()
    st.rerun()
texto = st.chat_input("Fala ai, Chefe...")
if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    if not chave_ok:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave no Secrets!"})
    else:
        resp = perguntar_havena(texto, tipo="texto")
        st.session_state.messages.append({"role": "assistant", "content": resp})
        salvar_memoria()
    st.rerun()
