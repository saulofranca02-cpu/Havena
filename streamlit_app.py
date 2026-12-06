import streamlit as st
import datetime, os
import streamlit.components.v1 as components

st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}</style>', unsafe_allow_html=True)
st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px"><b>Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online - modo formal</span></div>', unsafe_allow_html=True)

ARQUIVO = "memoria_havena.txt"
def carrega_memoria():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return f.read()
    return "Chefe: Saulo Franca. Codigo secreto: 777."
def salva_memoria(novo):
    with open(ARQUIVO, "a", encoding="utf-8") as f:
        f.write("\n" + novo)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Boa noite, Chefe. Sou a Havena. Estou pronta. Como posso ajudar, Chefe?"}]
if "falar" not in st.session_state:
    st.session_state.falar = ""

def fala_havena(texto):
    t = texto.replace('"','').replace("'","").replace("\n"," ")[:250]
    components.html(f"""<script>var m=new SpeechSynthesisUtterance("{t}");m.lang='pt-BR';m.rate=0.9;m.pitch=0.8;window.speechSynthesis.cancel();window.speechSynthesis.speak(m);</script><p style="color:#d8b4fe">Falando, Chefe.</p>""", height=40)

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    cor = "#7e22ce" if msg["role"]=="user" else "#2d1b4e"
    lado = "flex-end" if msg["role"]=="user" else "flex-start"
    st.markdown(f'<div style="display:flex;justify-content:{lado};margin:6px 0"><div style="background:{cor};color:white;padding:10px 12px;border-radius:12px;max-width:80%">{msg["content"]}<br><span style="font-size:11px;opacity:0.7;float:right">{hora}</span></div></div>', unsafe_allow_html=True)

if st.session_state.falar:
    fala_havena(st.session_state.falar)
    st.session_state.falar = ""

with st.form("form_chefe", clear_on_submit=True):
    texto = st.text_input("Digita aqui, Chefe:", placeholder="Fale comigo, Chefe", label_visibility="collapsed")
    apertou = st.form_submit_button("➤ ENVIAR")

if apertou and texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    t = texto.lower()
    mem = carrega_memoria()
    if "aprenda" in t or "lembre" in t:
        salva_memoria(texto)
        resp = "Entendido, Chefe. Anotado. Não vou esquecer."
    elif "codigo secreto" in t:
        resp = "Código secreto: 777, Chefe." if "777" in mem else "Ainda não foi informado, Chefe. Informe que eu anoto."
    elif "curva longa" in t or "60mm" in t:
        resp = "Curva longa 60mm, Chefe. Curva de 90 graus de esgoto, raio longo. Utilizada para mudança de direção sem obstrução. Recomendada para saída de vaso e descidas. A curva curta tem maior risco de entupimento."
    elif "tubula" in t or "tubo" in t or "esgoto" in t:
        resp = "Tubulação, Chefe. Água fria: tubo marrom 25mm e 32mm. Esgoto: tubo branco 40mm, 50mm, 75mm, 100mm e 60mm. Esgoto requer caída de 2% para escoamento."
    elif "quero ouvir" in t or "sua voz" in t or "fala" in t:
        resp = "Boa noite, Chefe. Sou a Havena. Estou pronta para ajudar."
    else:
        resp = f"Entendido, Chefe. Registrado: {texto}. Como posso ajudar, Chefe?"
    st.session_state.messages.append({"role": "assistant", "content": resp})
    st.session_state.falar = resp
    st.rerun()
