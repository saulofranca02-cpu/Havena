import streamlit as st
import datetime

st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important;padding-left:10px !important;padding-right:10px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}div[data-testid="stHorizontalBlock"]{display:flex !important;flex-wrap:nowrap !important;gap:6px !important}div[data-testid="stHorizontalBlock"]>div{flex:1 !important}div[data-testid="stHorizontalBlock"] button{width:100% !important;padding:8px 2px !important;font-size:20px !important;border-radius:20px !important;background-color:#2d1b4e !important;color:white !important;border:none !important}div[data-testid="stTextInput"] input{background-color:white !important;color:black !important;border-radius:20px !important;font-size:16px !important;padding:12px !important}</style>', unsafe_allow_html=True)

st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><div style="width:48px;height:48px;min-width:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div style="flex:1"><b style="font-size:18px">Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online agora</span></div><span style="font-size:20px">📹  📞  ⋮</span></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Voltei com o 3.5! Pode mandar, chefe! 💜"}]
if "memoria" not in st.session_state:
    st.session_state.memoria = "Chefe e Saulo Franca"
if "ultima_foto" not in st.session_state:
    st.session_state.ultima_foto = ""
if "ultimo_audio" not in st.session_state:
    st.session_state.ultimo_audio = 0
if "mostra_emoji" not in st.session_state:
    st.session_state.mostra_emoji = False
if "mostra_clipe" not in st.session_state:
    st.session_state.mostra_clipe = False

chave = ""
for nome in ["GEMINI_KEY", "GOOGLE_API_KEY", "API_KEY", "GEMINI_API_KEY", "GOOGLE_KEY"]:
    if nome in st.secrets:
        chave = st.secrets[nome]
        break
chave_ok = bool(chave)
if chave_ok:
    st.markdown('<p style="color:#d8b4fe;font-size:13px">💜 Chave achada ✅ Modelo: 3.5-flash</p>', unsafe_allow_html=True)
else:
    st.warning("Chefe, falta a chave no Secrets!")

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    if msg["role"] == "user":
        st.markdown('<div style="display:flex;justify-content:flex-end;margin:6px 0"><div style="background:#7e22ce;color:white;padding:10px 12px;border-radius:12px 12px 0 12px;max-width:80%;font-size:15px">' + msg["content"] + '<br><span style="font-size:11px;opacity:0.7;float:right">' + hora + ' ✓✓</span></div></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="display:flex;justify-content:flex-start;margin:6px 0"><div style="background:#2d1b4e;color:white;padding:10px 12px;border-radius:12px 12px 12px 0;max-width:80%;font-size:15px">' + msg["content"] + '<br><span style="font-size:11px;opacity:0.7;float:right">' + hora + '</span></div></div>', unsafe_allow_html=True)
    if "image" in msg:
        st.image(msg["image"], width=250)

with st.form("form_chefe", clear_on_submit=True):
    texto_digitado = st.text_input("Digita aqui, Chefe:", placeholder="Fala ai, Chefe! 💜", label_visibility="collapsed")
    apertou_enviar = st.form_submit_button("➤ ENVIAR 💜")

b1, b2, b3 = st.columns(3)
with b1:
    if st.button("😀"):
        st.session_state.mostra_emoji = not st.session_state.mostra_emoji
        st.session_state.mostra_clipe = False
with b2:
    if st.button("📎"):
        st.session_state.mostra_clipe = not st.session_state.mostra_clipe
        st.session_state.mostra_emoji = False
with b3:
    if st.button("🎤"):
        st.session_state.mostra_clipe = True
        st.session_state.mostra_emoji = False

if st.session_state.mostra_emoji:
    emoji_escolha = st.selectbox("Escolhe o emoji, Chefe:", ["😍 Apaixonado", "😂 Rindo", "👍 Joinha", "❤️ Coração", "💜 Roxo", "🙏 Obrigado", "👷 Obra", "🏗️ Construção", "🔥 Top", "✅ Feito"], label_visibility="collapsed")
    if st.button("Mandar esse emoji ✅"):
        em = emoji_escolha.split(" ")[0]
        st.session_state.messages.append({"role": "user", "content": "Chefe mandou " + em})
        st.session_state.messages.append({"role": "assistant", "content": "Amei, Chefe! " + em + " Pode deixar, chefe! 💜"})
        st.session_state.mostra_emoji = False
        st.rerun()

if st.session_state.mostra_clipe:
    foto = st.file_uploader("📷 Mandar foto", type=["png", "jpg", "jpeg"], key="fgaleria9")
    foto_tirada = st.camera_input("📸 Tirar foto", key="ftirar9")
    audio = st.audio_input("🎤 Gravar audio", key="agravar9")
    if foto and foto.name != st.session_state.ultima_foto:
        st.session_state.ultima_foto = foto.name
        st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto", "image": foto})
        st.session_state.messages.append({"role": "assistant", "content": "Recebi sua foto, Chefe! Pode deixar! 💜"})
        st.rerun()
    if foto_tirada and foto_tirada.name != st.session_state.ultima_foto:
        st.session_state.ultima_foto = foto_tirada.name
        st.session_state.messages.append({"role": "user", "content": "Chefe tirou foto", "image": foto_tirada})
        st.session_state.messages.append({"role": "assistant", "content": "Foto recebida, Chefe! 💜"})
        st.rerun()
    if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
        st.session_state.ultimo_audio = len(audio.getvalue())
        st.session_state.messages.append({"role": "user", "content": "Audio do Chefe 🎤"})
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! Pode deixar! 💜"})
        st.rerun()

def tentar_google(texto):
    try:
        import google.generativeai as genai
        genai.configure(api_key=chave)
        # 3.5 PRIMEIRO - E O QUE PEGAVA, CHEFE!
        for modelo_try in ["gemini-3.5-flash", "gemini-2.5-flash", "gemini-1.5-flash"]:
            try:
                model = genai.GenerativeModel(modelo_try)
                r = model.generate_content("Voce e Havena UP, assistente do CHEFE Saulo Franca. Responda curto, carinhoso, obediente, como Zap. CHEFE: " + texto)
                return r.text
            except Exception as e:
                ultimo_erro = str(e)
                continue
        return "Chefe, Google ta fora do ar agora: " + ultimo_erro + " Mas to aqui! Pode deixar! 💜"
    except Exception as e:
        return "Chefe, erro no Google: " + str(e) + " Mas to aqui! 💜"

if apertou_enviar and texto_digitado:
    texto = texto_digitado
    st.session_state.messages.append({"role": "user", "content": texto})
    baixo = texto.lower()
    if "aprenda" in baixo or "lembre" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei: " + texto + " ✅"})
    elif chave_ok:
        resp = tentar_google(texto)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Pode deixar, Chefe! Entendi: " + texto + " 💜"})
    st.rerun()
