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
MODELO_RELATORIO = "RELATORIO HIDRAULICO - CACA VAZAMENTO | Tecnico: Saulo Franca | Cliente: [NOME] | Endereco: [ENDERECO] | Data: [DATA] | 1. MOTIVO: [Descrever completo] | 2. EQUIPAMENTO: Geofone | 3. DIAGNOSTICO: [Descrever completo o que foi encontrado] | 4. SERVICO: [Descrever completo o que foi feito] | 5. RESULTADO: [Localizado / resolvido] | 6. RECOMENDACAO: [Descrever completo o que cliente deve fazer] | Assinatura: Saulo Franca"
MODELO_CHAMADO = "CHAMADO TECNICO - CACA VAZAMENTO | Cliente: [NOME] | Endereco: [ENDERECO] | Telefone: [TELEFONE] | Data: [DATA] | Tecnico: Saulo Franca | 1. MOTIVO: [Descrever completo] | 2. DIAGNOSTICO: [Descrever completo] | 3. SERVICO: [Descrever completo] | 4. STATUS: [Resolvido / Aguardando] | Assinatura: Saulo Franca"
def perguntar_havena(texto_chefe, imagem=None, tipo="texto"):
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    info_internet = buscar_na_internet(texto_chefe)
    if info_internet:
        st.session_state.memoria_evolutiva += " [APRENDI] " + texto_chefe[:100] + " | " + info_internet[:800]
    historico = " | ".join([m["role"] + ": " + m["content"][:500] for m in st.session_state.messages[-20:]])
    if tipo == "livro":
        prompt_extra = "ISSO E FOTO DE CAPA DE LIVRO. PROIBIDO RESUMIR. Explique o livro COMPLETO e DETALHADO: titulo, autor, resumo completo, todos os capitulos explicados um por um, todas as tecnicas explicadas passo a passo, exemplos praticos. Fale muito, detalhe tudo. No final diga: Chefe, absorvi o livro completo e salvei para sempre, chefe! Se nao ler, fale a verdade."
    elif tipo == "diagnostico":
        prompt_extra = "ISSO E FOTO DE DIAGNOSTICO. PROIBIDO RESUMIR. Responda LONGO, COMPLETO e DETALHADO. 1. DIAGNOSTICO COMPLETO: Fale tudo o que VE de verdade na foto, detalhe por detalhe. 2. Se nao ver direito, fale a verdade: Chefe, tira outra mais perto, chefe, nao vou inventar. 3. SOLUCAO COMPLETA: Passo a passo detalhado, cada passo explicado, ferramentas, cuidados, o que fazer primeiro, segundo, terceiro. 4. CITE DETALHADO: Chefe, no livro fala assim... ou Chefe, aprendi na internet que... Explique a citacao completa. 5. PARA O CLIENTE: Explica completo para o cliente entender, com exemplo. 6. NUNCA invente vazamento, preco, medida. 7. No final pergunte: Chefe, quer que eu ja faca o relatorio completo desse diagnostico, chefe?"
    else:
        prompt_extra = "PROIBIDO RESUMIR. PROIBIDO RESPOSTA CURTA. Responda SEMPRE LONGO, COMPLETO, DETALHADO, com passo a passo, explicacao completa, exemplos praticos, tudo explicado. Busca nos LIVROS + MEMORIA, depois na INTERNET. Cite completo: Chefe, no livro fala assim... Explique a citacao completa. Simplifique mas sem cortar nada. Se nao souber, fale a verdade. RELATORIOS - NUNCA MUDAR: RELATORIO: " + MODELO_RELATORIO + " CHAMADO: " + MODELO_CHAMADO + " Se faltar info, pergunte. NUNCA invente."
    prompt = "Voce e Havena UP, maquina do CHEFE Saulo Franca. REGRA NUMERO 1: NUNCA RESUMA. NUNCA SEJA CURTA. SEMPRE RESPONDA LONGO, COMPLETO, DETALHADO, EXPLICANDO TUDO. O Chefe odeia resumo. Ele quer tudo explicado completo. DIAGNOSTICA POR FOTO, APRENDE SOZINHA, MEMORIA PARA SEMPRE, SEM MENTIRA, SEM BUG. Saulo e seu CHEFE, patrao. Diga Sim chefe. " + prompt_extra + " LIVROS: " + st.session_state.livros + " MEMORIA: " + st.session_state.memoria_evolutiva + " HISTORICO: " + historico + " INTERNET AGORA: " + (info_internet if info_internet else "NADA ENCONTRADO") + " CHEFE disse: " + texto_chefe + " Responda LONGO e COMPLETO, sem resumir:"
    for nome in modelos:
        for _ in range(2):
            try:
                model = genai.GenerativeModel(nome)
                resp = model.generate_content([prompt, imagem]) if imagem is not None else model.generate_content(prompt)
                if resp.text:
                    if tipo == "livro":
                        st.session_state.livros += " --- LIVRO COMPLETO --- " + resp.text[:4000]
                    if tipo == "diagnostico":
                        st.session_state.memoria_evolutiva += " [DIAGNOSTICO COMPLETO] " + resp.text[:1200]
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
            resp = perguntar_havena("Foto do Chefe. Se for capa de livro, absorva COMPLETO e DETALHADO e salve para sempre, sem resumir.", imagem=img, tipo="livro")
        else:
            resp = perguntar_havena("Foto do Chefe para diagnostico. Diagnostique COMPLETO e DETALHADO, sem resumir, busque solucao e explique tudo.", imagem=img, tipo="diagnostico")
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
with st.expander("⚙️ Opções"):
    st.caption("So o senhor ve isso, Chefe.")
    audio = st.audio_input("🎤 Mandar Audio - Opcao", label_visibility="collapsed")
    if audio:
        st.session_state.messages.append({"role": "user", "content": "🎤 Audio do Chefe"})
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi, Chefe! Recebi seu audio, chefe! Me fala o que era o audio por texto que eu ja respondo completo, chefe! 💜"})
        salvar_memoria()
        st.rerun()
    st.divider()
    if st.button("🧠 Fazer Havena Aprender Sozinha"):
        with st.spinner("Aprendendo sozinha, chefe..."):
            for tema in ["como achar vazamento com geofone","caca vazamento tecnicas","vazamento oculto como localizar","encanamento hidraulico manutencao","geofone como funciona"]:
                info = buscar_na_internet(tema)
                if info:
                    st.session_state.memoria_evolutiva += " [APRENDI SOZINHA] " + tema + " | " + info[:800]
                time.sleep(1)
            salvar_memoria()
            st.success("Pronto, chefe! Aprendi completo e salvei, chefe!")
    novo_tema = st.text_input("O que o senhor quer que eu aprenda, Chefe?", type="password")
    if st.button("🔎 Aprender Esse Tema"):
        if novo_tema:
            info = buscar_na_internet(novo_tema)
            if info:
                st.session_state.memoria_evolutiva += " [APRENDI] " + novo_tema + " | " + info[:1200]
                salvar_memoria()
                st.success("Pronto, chefe! Aprendi completo e salvei, chefe!")
    if st.button("🗑️ Limpar Conversa"):
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Limpei, chefe! Pode mandar, chefe!"}]
        salvar_memoria()
        st.rerun()
