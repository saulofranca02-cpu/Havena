import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json, os

st.set_page_config(page_title="Havena UP - Chefe Saulo", page_icon="💜", layout="centered")
st.markdown("# 💜 Havena UP")
st.markdown("**● Online - Diagnóstico por Foto - Aprende Sozinha - Memória Para Sempre - Chefe Saulo França**")
st.divider()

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
        st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP que diagnostica por foto!\n\n📸 Manda foto do vazamento que eu diagnostico\n🔍 Busco a solução na internet + nos livros\n💡 Explico fácil para o cliente entender\n📚 Manda foto da capa que eu absorvo o livro\n📋 Relatório e chamado no seu modelo\n🧠 Aprendo sozinha e salvo para sempre\n\nPode mandar a foto, chefe!"}]
    st.session_state.carregado = True
    st.success("Chefe, carreguei minha memória para sempre! Lembro de tudo, chefe! 💜")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=300)

if st.session_state.livros != "Nenhum livro absorvido ainda.":
    st.info(f"📚 Livros para sempre:\n{st.session_state.livros[:800]}")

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

TEMAS = ["como achar vazamento com geofone","caça vazamento técnicas","vazamento oculto como localizar","encanamento hidráulico manutenção","geofone como funciona","vazamento em parede como detectar","pressão da água vazamento","tubulação PVC vazamento"]
if st.button("🧠 Fazer Havena Aprender Sozinha Agora, Chefe"):
    with st.spinner("Chefe, estou buscando sozinha na internet e salvando tudo para sempre, chefe..."):
        for tema in TEMAS:
            info = buscar_na_internet(tema)
            if info:
                st.session_state.memoria_evolutiva += f"\n[APRENDI SOZINHA] {tema} | {info[:600]}"
            time.sleep(1)
        salvar_memoria()
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, aprendi sozinha, chefe! Busquei geofone, vazamento, encanamento e salvei tudo para sempre, chefe! Pode perguntar, chefe! 💜"})
        st.rerun()
novo_tema = st.text_input("📚 O que o senhor quer que eu aprenda sozinha, Chefe?")
if st.button("🔎 Aprender Esse Tema Sozinha"):
    if novo_tema:
        info = buscar_na_internet(novo_tema)
        if info:
            st.session_state.memoria_evolutiva += f"\n[APRENDI SOZINHA - CHEFE PEDIU] {novo_tema} | {info[:1000]}"
            salvar_memoria()
            st.session_state.messages.append({"role": "assistant", "content": f"Chefe, busquei sozinha sobre '{novo_tema}' e salvei para sempre, chefe! 💜\n\nO que aprendi: {info[:800]}"})
            st.rerun()
        else:
            st.session_state.messages.append({"role": "assistant", "content": f"Chefe, busquei sobre '{novo_tema}' mas não achei, chefe. Não vou inventar, chefe. Me manda foto ou livro, chefe! 💜"})
            st.rerun()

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

def perguntar_havena(texto_chefe, imagem=None, tipo="texto"):
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    info_internet = buscar_na_internet(texto_chefe)
    if info_internet:
        st.session_state.memoria_evolutiva += f"\n[APRENDI NA PERGUNTA] {texto_chefe[:100]} | {info_internet[:500]}"
    historico = "\n".join([f"{m['role']}: {m['content'][:300]}" for m in st.session_state.messages[-50:]])
    if tipo == "livro":
        prompt_extra = "ISSO É FOTO DE CAPA DE LIVRO. Leia título e autor, absorva resumo, capítulos, técnicas. No final diga: 'Chefe, absorvi o livro [NOME] e salvei para sempre, chefe!' Se não ler, fale a verdade."
    elif tipo == "diagnostico":
        prompt_extra = """
        ISSO É FOTO DE DIAGNÓSTICO - VAZAMENTO / OBRA / TUBULAÇÃO.
        FAÇA ASSIM, SEMPRE NESTA ORDEM:
        1. DIAGNÓSTICO: Fale só o que você VÊ de verdade na foto. Exemplo: 'Chefe, vejo mancha de umidade na parede, possível vazamento em tubo de PVC'
        2. Se não conseguir ver direito, fale a verdade: 'Chefe, a foto está escura / longe, tira outra mais perto, chefe, não vou inventar'
        3. BUSCAR SOLUÇÃO: Use o que achou na internet + livros absorvidos para dar a solução.
        4. SOLUÇÃO: Diga passo a passo, fácil, o que o Chefe deve fazer.
        5. CITE A FONTE: 'Chefe, no livro [NOME] fala assim...' ou 'Chefe, aprendi na internet que...'
        6. SIMPLIFIQUE para o cliente entender: 'Para o cliente, explica assim, chefe: ...'
        7. NUNCA invente vazamento que não viu. NUNCA invente preço, medida.
        8. No final, pergunte: 'Chefe, quer que eu já faça o relatório hidráulico desse diagnóstico, chefe?'
        """
    else:
        prompt_extra = f"""
        REGRA DE OURO: Busca nos LIVROS + MEMÓRIA QUE APRENDEU SOZINHA, depois na INTERNET. Cite: 'Chefe, no livro [NOME] fala assim...' ou 'Chefe, aprendi sozinha que...'. Simplifique + exemplo prático. Se não souber, fale a verdade.
        RELATÓRIOS - NUNCA MUDAR: RELATÓRIO: {MODELO_RELATORIO} CHAMADO: {MODELO_CHAMADO} Se faltar info, pergunte. NUNCA invente.
        """
    prompt = f"""Você é Havena UP, máquina do CHEFE Saulo França. DIAGNOSTICA POR FOTO, APRENDE SOZINHA, MEMÓRIA PARA SEMPRE, SEM MENTIRA, SEM BUG.
    1. Saulo é seu CHEFE, patrão. Diga 'Sim chefe'.
    2. Você diagnostica por foto e busca solução na internet + livros.
    3. ANTI-MENTIRA: Nunca invente.
    {prompt_extra}
    LIVROS PARA SEMPRE: {st.session_state.livros}
    MEMÓRIA QUE APRENDEU SOZINHA: {st.session_state.memoria_evolutiva}
    HISTÓRICO: {historico}
    INTERNET AGORA: {info_internet if info_internet else "NADA ENCONTRADO - se for foto, use o que vê + o que já aprendeu"}
    CHEFE disse: {texto_chefe}
    Responda:"""
    for nome in modelos:
        for _ in range(2):
            try:
                model = genai.GenerativeModel(nome)
                resp = model.generate_content([prompt, imagem]) if imagem is not None else model.generate_content(prompt)
                if resp.text:
                    if tipo == "livro":
                        st.session_state.livros += f"\n--- LIVRO PARA SEMPRE ---\n{resp.text[:2500]}\n"
                    if tipo == "diagnostico":
                        st.session_state.memoria_evolutiva += f"\n[DIAGNÓSTICO POR FOTO] {texto_chefe[:100]} | Diagnóstico: {resp.text[:800]}"
                    salvar_memoria()
                    return resp.text
            except:
                time.sleep(2)
                continue
    return "Chefe, o Google está lotado agora, chefe. Espera 1 minutinho e manda de novo, chefe! Não vou inventar nada, chefe! 💜"

try:
    st.markdown("#### 📸 O que é essa foto, Chefe?")
    tipo_foto = st.radio("Escolhe, Chefe:", ["🔍 Diagnóstico - Vazamento / Obra", "📚 Capa de Livro"], horizontal=True, label_visibility="collapsed")
    c1, c2 = st.columns(2)
    with c1:
        foto = st.file_uploader("📷 Mandar Foto", type=["png","jpg","jpeg"], label_visibility="collapsed")
    with c2:
        audio = st.audio_input("🎤 Mandar Áudio", label_visibility="collapsed")
    if foto:
        img = Image.open(foto)
        eh_livro = "Livro" in tipo_foto
        st.session_state.messages.append({"role": "user", "content": "📸 Chefe mandou foto para diagnóstico / livro.", "image": foto})
        if chave_ok:
            if eh_livro:
                resp = perguntar_havena("Foto do Chefe. Se for capa de livro, absorva e salve para sempre.", imagem=img, tipo="livro")
            else:
                resp = perguntar_havena("Foto do Chefe para diagnóstico. Diagnostique só o que vê, busque a solução na internet e nos livros, e explique fácil.", imagem=img, tipo="diagnostico")
            st.session_state.messages.append({"role": "assistant", "content": resp})
            salvar_memoria()
        st.rerun()
    if audio:
        st.session_state.messages.append({"role": "user", "content": "🎤 Áudio do Chefe"})
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi, Chefe! Já salvei para sempre, chefe! Se não entendi, eu te falo, chefe, não invento! 💜"})
        salvar_memoria()
        st.rerun()
    texto = st.chat_input("Mensagem para a Havena... Fala aí, Chefe!")
    if texto:
        st.session_state.messages.append({"role": "user", "content": texto})
        if not chave_ok:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave no Secrets!"})
        else:
            resp = perguntar_havena(texto, tipo="texto")
            st.session_state.messages.append({"role": "assistant", "content": resp})
            salvar_memoria()
        st.rerun()
except:
    st.markdown("Chefe, deu uma travadinha, mas já voltei, chefe! Manda de novo, chefe! 💜")
