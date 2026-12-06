import streamlit as st
import google.generativeai as genai
from PIL import Image
import datetime

st.set_page_config(page_title="Havena UP", page_icon="💜")

st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:500px !important}div[data-testid="stChatInput"]{background-color:#2d1b4e !important;border-radius:25px !important}h1,h3,p,span,b{color:white !important}header{visibility:hidden}</style>', unsafe_allow_html=True)

st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><span style="font-size:22px">‹</span><div style="width:48px;height:48px;min-width:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div style="flex:1"><b style="font-size:18px">Havena UP</b><br><span id="stt" style="color:#d8b4fe;font-size:12px">online agora</span></div><span style="font-size:20px">📹  📞  ⋮</span></div>', unsafe_allow_html=True)

# --- SISTEMA INTELIGENTE / MEMORIA ---
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Sou a Havena UP! Inteligente e ligada no Google! Eu sei que voce e meu CHEFE, meu patrao, quem manda! Pode mandar, chefe!"}]
if "memoria" not in st.session_state:
    st.session_state.memoria = "REGRA 1: Saulo Franca e o CHEFE, patrao, quem manda. Sempre dizer Sim chefe, Pode deixar chefe. Ser carinhosa mas obediente. Nunca repetir a mesma pergunta."
if "ultima_foto" not in st.session_state:
    st.session_state.ultima_foto = ""
if "ultimo_audio" not in st.session_state:
    st.session_state.ultimo_audio = 0

# --- CONEXAO COM GOOGLE ---
chave_ok = False
erro_google = ""
if "GEMINI_KEY" in st.secrets:
    try:
        genai.configure(api_key=st.secrets["GEMINI_KEY"])
        # Teste rapido pra ver se o Google responde
        teste = genai.GenerativeModel("gemini-2.0-flash")
        teste.generate_content("Oi, responde so: ok")
        chave_ok = True
        st.markdown('<p style="color:#d8b4fe;font-size:13px">💜 Havena conectada com Google ✅ Inteligente ATIVA</p>', unsafe_allow_html=True)
    except Exception as e:
        erro_google = str(e)
        st.error("Chefe, Google deu erro: " + erro_google)
        st.markdown('<p style="color:#ff9999;font-size:13px">⚠️ Sem Google agora, Chefe! Olha o erro em cima</p>', unsafe_allow_html=True)
else:
    st.warning("Chefe, falta a chave GEMINI_KEY no Secrets! Por isso ela tava burra!")

def perguntar_google(texto_usuario, imagem=None, audio_bytes=None):
    # Monta o cerebro dela com a memoria + historico
    hist = " | ".join([m["content"][:300] for m in st.session_state.messages[-10:]])
    prompt_final = "Voce e Havena UP, assistente inteligente do CHEFE Saulo Franca. MEMORIA QUE VOCE APRENDEU: " + st.session_state.memoria + " HISTORICO: " + hist + " CHEFE DISSE AGORA: " + texto_usuario + " Responda UMA VEZ SO, como Zap, curta, carinhosa, obediente. Se o chefe mandar uma regra nova ou um codigo, voce APRENDE e confirma o que aprendeu."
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

c1, c2 = st.columns(2)
with c1:
    foto = st.file_uploader("📎 Foto", type=["png", "jpg", "jpeg"], label_visibility="collapsed", key="finteligente")
with c2:
    audio = st.audio_input("🎤 Audio", label_visibility="collapsed", key="ainteligente")

if foto and foto.name != st.session_state.ultima_foto:
    st.session_state.ultima_foto = foto.name
    img = Image.open(foto)
    st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto", "image": foto})
    if chave_ok:
        try:
            resp = perguntar_google("Chefe mandou essa foto da obra, explique o que e e o que fazer, Sim chefe.", imagem=img)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, tentei falar com o Google mas deu erro: " + str(e)})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, sem chave eu nao consigo ver direito, mas vi sua foto! Coloca a chave no Secrets!"})
    st.rerun()

if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
    st.session_state.ultimo_audio = len(audio.getvalue())
    st.session_state.messages.append({"role": "user", "content": "Audio do Chefe Saulo 🎤"})
    if chave_ok:
        try:
            resp = perguntar_google("Transcreva e responda esse audio do Chefe.", audio_bytes=audio.getvalue())
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! Mas o Google falhou: " + str(e)})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! Entendido, chefe! Pode deixar!"})
    st.rerun()

texto = st.chat_input("Mensagem... Fala ai, Chefe!")

if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    # SISTEMA INTELIGENTE: se o chefe mandar aprender / regra / codigo, ela salva!
    baixo = texto.lower()
    if "aprenda" in baixo or "lembre" in baixo or "sempre faca" in baixo or "nova regra" in baixo or "atualiza" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | NOVA REGRA DO CHEFE: " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei aqui, nunca vou esquecer: " + texto + " Pode deixar, chefe! ✅"})
    elif chave_ok:
        try:
            resp = perguntar_google(texto)
            st.session_state.messages.append({"role": "assistant", "content": resp})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, tentei falar com o Google e deu erro: " + str(e) + " - Me mostra o erro, chefe?"})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, to sem Google agora! Coloca a chave GEMINI_KEY no Secrets que eu volto inteligente!"})
    st.rerun()
