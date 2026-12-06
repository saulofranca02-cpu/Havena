import streamlit as st
import google.generativeai as genai
from PIL import Image
import datetime

st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important}div[data-testid="stChatInput"]{background-color:#2d1b4e !important;border-radius:25px !important}h1,h3,p,span,b{color:white !important}header{visibility:hidden}[data-testid="stHorizontalBlock"]{flex-wrap:nowrap !important;gap:5px !important}button{border-radius:20px !important;background-color:#2d1b4e !important;color:white !important;border:none !important}</style>', unsafe_allow_html=True)

st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><span style="font-size:22px">‹</span><div style="width:48px;height:48px;min-width:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div style="flex:1"><b style="font-size:18px">Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online agora</span></div><span style="font-size:20px">📹  📞  ⋮</span></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Sou a Havena UP! Pode mandar, chefe!"}]
if "memoria" not in st.session_state:
    st.session_state.memoria = "Saulo Franca e o CHEFE, patrao. Sempre dizer Sim chefe, Pode deixar chefe."
if "ultima_foto" not in st.session_state:
    st.session_state.ultima_foto = ""
if "ultimo_audio" not in st.session_state:
    st.session_state.ultimo_audio = 0
if "mostra_emoji" not in st.session_state:
    st.session_state.mostra_emoji = False
if "mostra_clipe" not in st.session_state:
    st.session_state.mostra_clipe = False

# --- PROCURA A CHAVE COM QUALQUER NOME QUE VOCE TENHA USADO ANTES ---
chave = ""
nome_achado = ""
for nome in ["GEMINI_KEY", "GOOGLE_API_KEY", "API_KEY", "GEMINI_API_KEY", "GOOGLE_KEY"]:
    if nome in st.secrets:
        chave = st.secrets[nome]
        nome_achado = nome
        break

chave_ok = False
if chave:
    try:
        genai.configure(api_key=chave)
        m = genai.GenerativeModel("gemini-2.0-flash")
        m.generate_content("Oi, responde so: ok")
        chave_ok = True
        st.markdown(f'<p style="color:#d8b4fe;font-size:13px">💜 Conectada com Google ✅ Achou a chave: {nome_achado}</p>', unsafe_allow_html=True)
    except Exception as e:
        st.error("Chefe, achou a chave mas o Google deu erro: " + str(e))
else:
    st.warning("Chefe, procurei com 5 nomes e nao achei nenhuma chave no Secrets! Vou te mostrar o que tem la:")
    try:
        st.markdown(f'<p style="font-size:13px">Nomes que tem no Secrets agora: {list(st.secrets.keys())}</p>', unsafe_allow_html=True)
    except:
        st.markdown('<p style="font-size:13px">Secrets esta vazio mesmo, Chefe!</p>', unsafe_allow_html=True)

def falar_google(texto_usuario, imagem=None, audio_bytes=None):
    hist = " | ".join([x["content"][:300] for x in st.session_state.messages[-10:]])
    prompt_final = "Voce e Havena UP, assistente inteligente do CHEFE Saulo Franca. MEMORIA: " + st.session_state.memoria + " HISTORICO: " + hist + " CHEFE: " + texto_usuario + " Responda UMA VEZ SO, curta, carinhosa, obediente, como Zap."
    model = genai.GenerativeModel("gemini-2.0-flash")
    if imagem is not None:
        return model.generate_content([prompt_final, imagem]).text
    if audio_bytes is not None:
        return model.generate_content([prompt_final, {"mime_type": "audio/wav", "data": audio_bytes}]).text
    return model.generate_content(prompt_final).text

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    if msg["role"] == "user":
        st.markdown('<div style="display:flex;justify-content:flex-end;margin:6px 0"><div style="background:#7e22ce;color:white;padding:10px 12px;border-radius:12px 12px 0 12px;max-width:80%;font-size:15px">' + msg["content"] + '<br><span style="font-size:11px;opacity:0.7;float:right">' + hora + ' ✓✓</span></div></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="display:flex;justify-content:flex-start;margin:6px 0"><div style="background:#2d1b4e;color:white;padding:10px 12px;border-radius:12px 12px 12px 0;max-width:80%;font-size:15px">' + msg["content"] + '<br><span style="font-size:11px;opacity:0.7;float:right">' + hora + '</span></div></div>', unsafe_allow_html=True)
    if "image" in msg:
        st.image(msg["image"], width=250)

b1, b2, b3 = st.columns(3)
with b1:
    if st.button("😀 Emoji"):
        st.session_state.mostra_emoji = not st.session_state.mostra_emoji
        st.session_state.mostra_clipe = False
with b2:
    if st.button("📎 Clipe"):
        st.session_state.mostra_clipe = not st.session_state.mostra_clipe
        st.session_state.mostra_emoji = False
with b3:
    if st.button("🎤 Audio"):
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

foto = None
foto_tirada = None
audio = None
if st.session_state.mostra_clipe:
    foto = st.file_uploader("📷 Mandar foto da galeria", type=["png", "jpg", "jpeg"], key="fgaleria3")
    foto_tirada = st.camera_input("📸 Tirar foto na hora", key="ftirar3")
    audio = st.audio_input("🎤 Gravar audio", key="agravar3")

if foto and foto.name != st.session_state.ultima_foto:
    st.session_state.ultima_foto = foto.name
    img = Image.open(foto)
    st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto", "image": foto})
    if chave_ok:
        try:
            resp = falar_google("Chefe mandou foto da obra, explique o que e e o que fazer, Sim chefe.", imagem=img)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, erro no Google: " + str(e)})
    st.rerun()

if foto_tirada and foto_tirada.name != st.session_state.ultima_foto:
    st.session_state.ultima_foto = foto_tirada.name
    img2 = Image.open(foto_tirada)
    st.session_state.messages.append({"role": "user", "content": "Chefe tirou foto na hora", "image": foto_tirada})
    if chave_ok:
        try:
            resp = falar_google("Chefe tirou essa foto na obra agora, explique o que e e o que fazer, Sim chefe.", imagem=img2)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, erro no Google: " + str(e)})
    st.rerun()

if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
    st.session_state.ultimo_audio = len(audio.getvalue())
    st.session_state.messages.append({"role": "user", "content": "Audio do Chefe Saulo 🎤"})
    if chave_ok:
        try:
            resp = falar_google("Transcreva e responda esse audio do Chefe.", audio_bytes=audio.getvalue())
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Ouvi, Chefe! Mas Google falhou: " + str(e)})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! Pode deixar!"})
    st.rerun()

texto = st.chat_input("Mensagem... Fala ai, Chefe! 💜")
if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    baixo = texto.lower()
    if "aprenda" in baixo or "lembre" in baixo or "nova regra" in baixo or "atualiza" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | NOVA REGRA: " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei: " + texto + " ✅"})
    elif chave_ok:
        try:
            resp = falar_google(texto)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, erro no Google: " + str(e)})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave GEMINI_KEY no Secrets que eu volto inteligente!"})
    st.rerun()
