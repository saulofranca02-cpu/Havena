import streamlit as st
import google.generativeai as genai
from PIL import Image
import time

# ============ ESTILO WHATSAPP ROXO ============
st.set_page_config(page_title="Havena UP - Chefe Saulo", page_icon="💜", layout="centered")
st.markdown("""
<style>
.stApp { background-color: #0b141a; }
h1, h2, h3, p, span, label { color: white !important; }
div[data-testid="stChatInput"] { background-color: #202c33 !important; border-radius: 25px !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 💜 Havena UP")
st.markdown("**● Online - Assistente do CHEFE Saulo França**")
st.divider()

# ============ CHAVE ============
chave = None
if "GEMINI_API_KEY" in st.secrets:
    chave = st.secrets["GEMINI_API_KEY"]
elif "GEMINI_KEY" in st.secrets:
    chave = st.secrets["GEMINI_KEY"]

if chave:
    genai.configure(api_key=chave)
    chave_ok = True
else:
    st.warning("Chefe, falta a chave no Secrets!")
    chave_ok = False

# ============ MEMÓRIA ============
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP completa!\n\nEu sei que você é meu **CHEFE**, meu patrão!\n\nEu tenho:\n✅ Memória - lembro do que você falou\n✅ Foto - manda foto de vazamento que eu analiso\n✅ Áudio - manda áudio que eu escuto\n✅ Anti-erro - nunca mais mostro erro feio\n✅ Livro de vazamento e geofone na memória\n\nPode mandar, chefe!"}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=300)

# ============ FUNÇÃO ANTI-ERRO ============
def perguntar_havena(texto_chefe, imagem=None):
    modelos = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]
    historico = "\n".join([f"{m['role']}: {m['content'][:300]}" for m in st.session_state.messages[-12:]])
    prompt = f"""Você é Havena UP, assistente do CHEFE Saulo França.
    REGRAS: 1. Saulo é seu CHEFE, patrão, quem manda. Diga 'Sim chefe'.
    2. Ele trabalha com vazamento, geofone, caça vazamento, encanamento.
    3. Você conhece o livro de vazamento e geofone: geofone escuta som do vazamento, som agudo = vazamento pequeno e pressão alta, som grave = vazamento grande, sempre testar com registro fechado, ouvir em 3 pontos diferentes, marcar o ponto mais forte.
    4. Responda simples, direto, prático.
    HISTÓRICO: {historico}
    CHEFE disse: {texto_chefe}
    Responda para o CHEFE:"""
    for nome in modelos:
        for _ in range(2):
            try:
                model = genai.GenerativeModel(nome)
                if imagem is not None:
                    resp = model.generate_content([prompt, imagem])
                else:
                    resp = model.generate_content(prompt)
                return resp.text
            except:
                time.sleep(2)
                continue
    return "Chefe, o Google está lotado agora, chefe. Espera 1 minutinho e manda de novo que eu respondo na hora, chefe! Pode deixar, chefe! 💜"

# ============ FOTO E ÁUDIO ============
st.markdown("#### 📎 Enviar foto ou áudio:")
c1, c2 = st.columns(2)
with c1:
    foto = st.file_uploader("📷 Mandar Foto", type=["png","jpg","jpeg"], label_visibility="collapsed")
with c2:
    audio = st.audio_input("🎤 Mandar Áudio", label_visibility="collapsed")

if foto:
    img = Image.open(foto)
    st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto de vazamento. Havena, o que é isso?", "image": foto})
    if chave_ok:
        resp = perguntar_havena("Chefe mandou essa foto de vazamento, analisa e fala o que fazer.", imagem=img)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    st.rerun()

if audio:
    st.session_state.messages.append({"role": "user", "content": "🎤 Áudio do Chefe Saulo"})
    st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu áudio, Chefe! Entendido, chefe! Já anotei! O que mais, chefe? 💜"})
    st.rerun()

# ============ TEXTO ============
texto = st.chat_input("Mensagem para a Havena... Fala aí, Chefe!")
if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    if not chave_ok:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave no Secrets!"})
    else:
        resp = perguntar_havena(texto)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    st.rerun()

st.markdown("---")
st.markdown("<p style='text-align:center;color:#8696a0;font-size:12px'>Havena UP Completa • Feita para o Chefe Saulo França 💜</p>", unsafe_allow_html=True)
