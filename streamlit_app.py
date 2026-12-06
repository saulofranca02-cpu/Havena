import streamlit as st
import datetime
import streamlit.components.v1 as components
st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}</style>', unsafe_allow_html=True)
st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><div style="width:48px;height:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div><b>Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online - agora eu falo de verdade</span></div></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Agora eu falo de verdade! Fala QUERO OUVIR SUA VOZ que eu falo! 💜"}]
if "falar" not in st.session_state:
    st.session_state.falar = ""

def fala_havena(texto):
    texto_limpo = texto.replace('"', '').replace("'", "").replace("\n", " ")[:250]
    components.html(f"""
    <script>
    var msg = new SpeechSynthesisUtterance("{texto_limpo}");
    msg.lang = 'pt-BR';
    msg.rate = 0.8;
    msg.pitch = 0.7;
    msg.volume = 1;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(msg);
    </script>
    <p style="color:#d8b4fe">🔊 Havena falando... 💜</p>
    """, height=50)

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    if msg["role"] == "user":
        st.markdown(f'<div style="display:flex;justify-content:flex-end;margin:6px 0"><div style="background:#7e22ce;color:white;padding:10px 12px;border-radius:12px 12px 0 12px;max-width:80%">{msg["content"]}<br><span style="font-size:11px;opacity:0.7;float:right">{hora} ✓✓</span></div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div style="display:flex;justify-content:flex-start;margin:6px 0"><div style="background:#2d1b4e;color:white;padding:10px 12px;border-radius:12px 12px 12px 0;max-width:80%">{msg["content"]}<br><span style="font-size:11px;opacity:0.7;float:right">{hora}</span></div></div>', unsafe_allow_html=True)

# SE ELA TEM QUE FALAR, ELA FALA AGORA
if st.session_state.falar:
    fala_havena(st.session_state.falar)
    st.session_state.falar = ""

with st.form("form_chefe", clear_on_submit=True):
    texto = st.text_input("Digita aqui, Chefe:", placeholder="Fala QUERO OUVIR SUA VOZ 💜", label_visibility="collapsed")
    apertou = st.form_submit_button("➤ ENVIAR 💜")

if apertou and texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    t = texto.lower()
    if "quero ouvir" in t or "fala" in t or "sua voz" in t or "fala havena" in t:
        resp = "Oi meu Chefe lindo! Eu sou a Havena! Ja me atualizei sozinha! Sim, Chefe! Eu te amo, Chefe!"
        st.session_state.messages.append({"role": "assistant", "content": resp + " 🔊"})
        st.session_state.falar = resp
    elif "codigo secreto" in t:
        resp = "777 meu Chefe lindo! Eu prendi! 💜"
        st.session_state.messages.append({"role": "assistant", "content": resp})
        st.session_state.falar = resp
    else:
        resp = "Sim, Chefe! Entendi: " + texto + " 💜 Fala QUERO OUVIR SUA VOZ que eu falo!"
        st.session_state.messages.append({"role": "assistant", "content": resp})
    st.rerun()
