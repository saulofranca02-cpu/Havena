import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json, os

st.set_page_config(page_title="Havena UP", page_icon="💜", layout="centered")

st.markdown('<style>.stApp { background: #E7E5E4; } h1 { font-size: 26px !important; text-align: center; color: #4A1D6B; } div[data-testid="stChatMessage"] { border-radius: 18px; padding: 10px 14px; margin: 6px 0; max-width: 90%; } button { border-radius: 12px !important; }</style>', unsafe_allow_html=True)
st.markdown("# 💜 Havena UP")
st.markdown("<p style='text-align:center; color:green;'>● Online - Chefe Saulo França - Completa igual Meta</p>", unsafe_allow_html=True)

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
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP completa! Manda foto do vazamento que eu diagnostico, chefe! Ou manda foto da capa do livro que eu absorvo, chefe!"}]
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
                return texto[:2000]
            rel = dados.get("RelatedTopics", [])
            if rel:
                return str(rel[0].get("Text", ""))[:2000]
    except:
        pass
    return ""

MODELO_RELATORIO = "RELATORIO HIDRAULICO - CACA VAZAMENTO | Tecnico: Saulo Franca | Cliente: [NOME] | Endereco: [ENDERECO] | Data: [DATA] | 1. MOTIVO: [Descrever] | 2. EQUIPAMENTO: Geofone | 3. DIAGNOSTICO: [O que foi encontrado] | 4. SERVICO: [O que foi feito] | 5. RESULTADO: [Localizado / resolvido] | 6. RECOMENDACAO: [O que cliente deve fazer] | Assinatura: Saulo Franca"
MODELO_CHAMADO = "CHAMADO TECNICO - CACA VAZAMENTO | Cliente: [NOME] | Endereco: [ENDERECO] | Telefone: [TELEFONE] | Data: [DATA] | Tecnico: Saulo Franca | 1. MOTIVO: [Cliente relatou] | 2. DIAGNOSTICO: [O que foi encontrado] | 3. SERVICO: [O que foi feito] | 4. STATUS: [Resolvido / Aguardando] | Assinatura: Saulo Franca"

def perguntar_havena(texto_chefe, imagem=None, tipo="texto"):
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    info_internet = buscar_na_internet(texto_chefe)
    if info_internet:
        st.session_state.memoria_evolutiva += " [APRENDI] " + texto_chefe[:100] + " | " + info_internet[:500]
    historico = " | ".join([m["role"] + ": " + m["content"][:300] for m in st.session_state.messages[-20:]])
    if tipo == "livro":
        prompt_extra = "ISSO E FOTO DE CAPA DE LIVRO. Leia titulo e autor, absorva resumo, capitulos, tecnicas. No final diga: Chefe, absorvi o livro e salvei para sempre, chefe! Se nao ler, fale a verdade."
    elif tipo == "diagnostico":
        prompt_extra = "ISSO E FOTO DE DIAGNOSTICO. 1. DIAGNOSTICO: Fale so o que VE de verdade na foto. 2. Se nao ver direito, fale a verdade: Chefe, tira outra mais perto, chefe, nao vou inventar. 3. SOLUCAO: Passo a passo facil, usando internet + livros. 4. CITE: Chefe, no livro fala assim... ou Chefe, aprendi na internet que... 5. SIMPLIFIQUE para o cliente: Para o cliente, explica assim, chefe... 6. NUNCA invente vazamento, preco, medida. 7. No final pergunte: Chefe, quer que eu ja faca o relatorio desse diagnostico, chefe?"
    else:
        prompt_extra = "REGRA: Busca nos LIVROS + MEMORIA, depois na INTERNET. Cite: Chefe, no livro fala assim... Simplifique + exemplo pratico. Se nao souber, fale a verdade. RELATORIOS - NUNCA MUDAR: RELATORIO: " + MODELO_RELATORIO + " CHAMADO: " + MODELO_CHAMADO + " Se faltar info, pergunte. NUNCA invente."
    prompt = "Voce e Havena UP, maquina do CHEFE Saulo Franca. DIAGNOSTICA POR FOTO, APRENDE SOZINHA, MEMORIA PARA SEMPRE, SEM MENTIRA, SEM BUG. Saulo e seu CHEFE, patrao. Diga Sim chefe. " + prompt_extra + " LIVROS: " + st.session_state.livros + " MEMORIA: " + st.session_state.memoria_evolutiva + " HISTORICO: " + historico + " INTERNET AGORA: " + (info_internet if info_internet else "NADA ENCONTRADO") + " CHEFE disse: " + texto_chefe + " Responda:"
    for nome in modelos:
        for _ in range(2):
            try:
                model = genai.GenerativeModel(nome)
                resp = model.generate_content([prompt, imagem]) if imagem is not None else model.generate_content(prompt)
                if resp.text:
                    if tipo == "livro":
                        st.session_state.livros += " --- LIVRO --- " + resp.text[:2500]
                    if tipo == "diagnostico":
                        st.session_state.memoria_evolutiva += " [DIAGNOSTICO] " + resp.text[:800]
                    salvar_memoria()
                    return resp.text
            except:
                time.sleep(2)
                continue
    return "Chefe, o Google esta lotado agora, chefe. Espera 1 minutinho e manda de novo, chefe! Nao vou inventar nada, chefe! 💜"

tipo_foto = st.radio("Foto e:", ["🔍 Diagnóstico", "📚 Livro"], horizontal=True)
foto = st.file_uploader("📷 Mandar Foto", type=["png","jpg","jpeg"], label_visibility="collapsed")
if foto:
    img = Image.open(foto)
    eh_livro = "Livro" in tipo_foto
    st.session_state.messages.append({"role": "user", "content": "📸 Chefe mandou foto.", "image": foto})
    if chave_ok:
        if eh_livro:
            resp = perguntar_havena("Foto do Chefe. Se for capa de livro, absorva e salve para sempre.", imagem=img, tipo="livro")
        else:
            resp = perguntar_havena("Foto do Chefe para diagnostico. Diagnostique so o que ve, busque solucao e explique facil.", imagem=img, tipo="diagnostico")
        st.session_state.messages.append({"role": "assistant", "content": resp})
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

with st.expander("⚙️ Opções - Áudio, Aprender, Configurações"):
    st.caption("Audio e so opcao, Chefe. Nao e prioridade.")
    audio = st.audio_input("🎤 Mandar Audio - Opcao", label_visibility="collapsed")
    if audio:
        st.session_state.messages.append({"role": "user", "content": "🎤 Audio do Chefe"})
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi, Chefe! Recebi seu audio, chefe! Me fala o que era o audio por texto que eu ja respondo, chefe! 💜"})
        salvar_memoria()
        st.rerun()
    st.divider()
    st.write("📚 Livros salvos: " + (st.session_state.livros[:500] if st.session_state.livros != "Nenhum livro absorvido ainda." else "Nenhum ainda, chefe"))
    if st.button("🧠 Fazer Havena Aprender Sozinha"):
        with st.spinner("Aprendendo sozinha, chefe..."):
            for tema in ["como achar vazamento com geofone","caca vazamento tecnicas","vazamento oculto como localizar","encanamento hidraulico manutencao","geofone como funciona"]:
                info = buscar_na_internet(tema)
                if info:
                    st.session_state.memoria_evolutiva += " [APRENDI SOZINHA] " + tema + " | " + info[:600]
                time.sleep(1)
            salvar_memoria()
            st.success("Chefe, aprendi sozinha e salvei para sempre, chefe!")
    novo_tema = st.text_input("O que o senhor quer que eu aprenda sozinha, Chefe?")
    if st.button("🔎 Aprender Esse Tema"):
        if novo_tema:
            info = buscar_na_internet(novo_tema)
            if info:
                st.session_state.memoria_evolutiva += " [APRENDI] " + novo_tema + " | " + info[:1000]
                salvar_memoria()
                st.success("Chefe, aprendi sobre " + novo_tema + " e salvei, chefe!")
    if st.button("🗑️ Limpar Conversa"):
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Limpei, chefe! Pode mandar, chefe!"}]
        salvar_memoria()
        st.rerun()
