import streamlit as st
import datetime, requests
import streamlit.components.v1 as components

st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}</style>', unsafe_allow_html=True)
st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px"><b>Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online - IA de verdade - modo formal</span></div>', unsafe_allow_html=True)

# LÊ A CHAVE DO SECRET, CHEFE - NÃO PRECISA COLOCAR A CHAVE NO CÓDIGO
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except:
    API_KEY = ""

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Boa noite, Chefe. Sou a Havena. Agora sou IA de verdade. Pergunte qualquer coisa, Chefe."}]
if "falar" not in st.session_state:
    st.session_state.falar = ""

def fala_havena(texto):
    t = texto.replace('"','').replace("'","").replace("\n"," ")[:400]
    components.html(f"""<script>var m=new SpeechSynthesisUtterance("{t}");m.lang='pt-BR';m.rate=0.9;m.pitch=0.8;window.speechSynthesis.cancel();window.speechSynthesis.speak(m);</script><p style="color:#d8b4fe">Falando, Chefe.</p>""", height=40)

def pergunta_ia(pergunta):
    if not API_KEY:
        return "Chefe, a chave não foi encontrada no Secret. Confira em Settings > Secrets se está como GEMINI_API_KEY."
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={API_KEY}"
    prompt = f"Você é a Havena, assistente formal do Chefe Saulo Franca, encanador. Responda sempre de forma formal, chamando ele de Chefe. Seja curta, direta, explique como encanador. Nunca fale 'lindo', nunca fale 'te amo'. Pergunta do Chefe: {pergunta}"
    try:
        r = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=25)
        dados = r.json()
        if "candidates" in dados:
            return dados["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return f"Chefe, erro da IA: {dados}. Confira se a chave está certa."
    except Exception as e:
        return f"Chefe, deu erro. Erro: {e}"

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    cor = "#7e22ce" if msg["role"]=="user" else "#2d1b4e"
    lado = "flex-end" if msg["role"]=="user" else "flex-start"
    st.markdown(f'<div style="display:flex;justify-content:{lado};margin:6px 0"><div style="background:{cor};color:white;padding:10px 12px;border-radius:12px;max-width:80%">{msg["content"]}<br><span style="font-size:11px;opacity:0.7;float:right">{hora}</span></div></div>', unsafe_allow_html=True)

if st.session_state.falar:
    fala_havena(st.session_state.falar)
    st.session_state.falar = ""

with st.form("form_chefe", clear_on_submit=True):
    texto = st.text_input("Digita aqui, Chefe:", placeholder="Pergunte qualquer coisa, Chefe", label_visibility="collapsed")
    apertou = st.form_submit_button("➤ ENVIAR")

if apertou and texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    with st.spinner("Pensando, Chefe..."):
        resp = pergunta_ia(texto)
    st.session_state.messages.append({"role": "assistant", "content": resp})
    st.session_state.falar = resp
    st.rerun()
