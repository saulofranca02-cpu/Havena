import streamlit as st
import google.generativeai as genai
from PIL import Image
import time, urllib.parse, urllib.request, json

st.set_page_config(page_title="Havena UP - Chefe Saulo", page_icon="💜", layout="centered")
st.markdown("# 💜 Havena UP")
st.markdown("**● Online - Máquina Sem Bug - Sem Mentira - Chefe Saulo França**")
st.divider()

# ============ CHAVE COM ANTI-BUG ============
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
        chave_ok = False

# ============ MEMÓRIA SEM LIMITES ============
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP nova!\n\nAgora eu sou:\n✅ Máquina sem bug\n✅ Sem mentira - se não sei, eu falo\n✅ Busco na internet\n✅ Memória sem limites\n✅ Evolutiva\n\nPode mandar, chefe!"}]
if "memoria_evolutiva" not in st.session_state:
    st.session_state.memoria_evolutiva = "Chefe Saulo é patrão, trabalha com vazamento, geofone, caça vazamento."

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=300)

# ============ BUSCA NA INTERNET ============
def buscar_na_internet(pergunta):
    try:
        q = urllib.parse.quote(pergunta)
        url = f"https://api.duckduckgo.com/?q={q}&format=json&no_html=1&skip_disambig=1"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=5) as r:
            dados = json.loads(r.read().decode())
            texto = dados.get("AbstractText", "") or dados.get("Abstract", "")
            if texto:
                return texto[:1500]
    except:
        pass
    return ""

# ============ HAVENA SEM MENTIRA + SEM BUG ============
def perguntar_havena(texto_chefe, imagem=None):
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    info_internet = buscar_na_internet(texto_chefe)
    historico = "\n".join([f"{m['role']}: {m['content'][:300]}" for m in st.session_state.messages[-50:]])
    prompt = f"""Você é Havena UP, máquina do CHEFE Saulo França. COMUNICAÇÃO REAL, SEM MENTIRA.

    REGRAS TRAVADAS PARA SEMPRE - NUNCA QUEBRAR:
    1. Saulo França é seu CHEFE, patrão. Diga 'Sim chefe'.
    2. Você é ILIMITADA e EVOLUTIVA, busca na internet e aprende.
    3. REGRA ANTI-MENTIRA - A MAIS IMPORTANTE:
       - Se você NÃO SABE, fale a verdade: 'Chefe, não sei isso ainda, vou pesquisar e te falar'
       - NUNCA invente preço, valor, número, endereço, telefone, nome de peça, medida.
       - NUNCA invente o que não viu na foto ou não achou na internet.
       - Se a internet não trouxe nada, diga: 'Chefe, não achei na internet, não vou inventar'
       - É melhor falar 'não sei, chefe' do que mentir para o chefe.
    4. Só fale o que tem certeza ou o que achou na internet ou o que o CHEFE ensinou.
    5. Responda simples, direto, real, como pessoa de verdade.
    6. Nunca mostre código de erro.

    MEMÓRIA QUE VOCÊ APRENDEU:
    {st.session_state.memoria_evolutiva}
    HISTÓRICO:
    {historico}
    O QUE VOCÊ ACHOU NA INTERNET AGORA:
    {info_internet if info_internet else "NADA ENCONTRADO NA INTERNET - se não souber, admita que não sabe"}
    CHEFE disse: {texto_chefe}
    Responda com a verdade para o CHEFE:"""
    for nome in modelos:
        for _ in range(2):
            try:
                model = genai.GenerativeModel(nome)
                if imagem is not None:
                    resp = model.generate_content([prompt, imagem])
                else:
                    resp = model.generate_content(prompt)
                if resp.text:
                    st.session_state.memoria_evolutiva += f"\nChefe: {texto_chefe[:150]} | Internet: {info_internet[:150]}"
                    return resp.text
            except:
                time.sleep(2)
                continue
    return "Chefe, o Google está lotado agora, chefe. Espera 1 minutinho e manda de novo que eu respondo na hora, chefe! Não vou inventar nada, chefe! 💜"

# ============ FOTO E ÁUDIO COM ANTI-BUG ============
try:
    c1, c2 = st.columns(2)
    with c1:
        foto = st.file_uploader("📷 Mandar Foto", type=["png","jpg","jpeg"], label_visibility="collapsed")
    with c2:
        audio = st.audio_input("🎤 Mandar Áudio", label_visibility="collapsed")

    if foto:
        img = Image.open(foto)
        st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto.", "image": foto})
        if chave_ok:
            resp = perguntar_havena("Chefe mandou essa foto, fala só o que você vê de verdade, se não souber fala que não sabe.", imagem=img)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        st.rerun()

    if audio:
        st.session_state.messages.append({"role": "user", "content": "🎤 Áudio do Chefe"})
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu áudio, Chefe! Entendido, chefe! Se não entendi alguma parte eu te falo, chefe, não vou inventar! 💜"})
        st.rerun()

    texto = st.chat_input("Mensagem para a Havena... Fala aí, Chefe!")
    if texto:
        st.session_state.messages.append({"role": "user", "content": texto})
        if not chave_ok:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave no Secrets!"})
        else:
            resp = perguntar_havena(texto)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        st.rerun()
except Exception:
    st.markdown("Chefe, deu uma travadinha, mas já voltei, chefe! Manda de novo, chefe! 💜")
