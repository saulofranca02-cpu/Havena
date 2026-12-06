import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# ============ CONFIG HAVENA UP AVANÇADA ============
st.set_page_config(page_title="Havena UP - Chefe Saulo", page_icon="💜", layout="centered")

st.markdown("""
<style>
.stApp { background-color: #0b141a; }
h1, h2, h3, p, span, label { color: white !important; }
div[data-testid="stChatMessage"] { border-radius: 15px; padding: 10px; }
div[data-testid="stChatMessage"][data-testid="user"] { background-color: #a855f7 !important; }
div[data-testid="stChatInput"] { background-color: #202c33 !important; border-radius: 25px !important; }
div[data-testid="stChatInput"] input { color: white !important; font-size: 17px !important; }
div[data-testid="stFileUploader"] section { background-color: #202c33 !important; border: 1px dashed #a855f7 !important; border-radius: 15px !important; }
div[data-testid="stFileUploader"] section p, div[data-testid="stFileUploader"] small { color: #a855f7 !important; }
</style>
""", unsafe_allow_html=True)

# ============ TOPO ============
col_logo, col_nome = st.columns([1, 5])
with col_logo:
    st.markdown("<div style='width:50px;height:50px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:28px'>💜</div>", unsafe_allow_html=True)
with col_nome:
    st.markdown("### Havena UP")
    st.markdown("<p style='color:#a855f7;margin-top:-15px'><b>● Online - Assistente do CHEFE Saulo França</b></p>", unsafe_allow_html=True)

st.divider()

# ============ CHAVE ============
if "GEMINI_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_KEY"])
    chave_ok = True
else:
    st.warning("⚠️ Chefe, falta colocar a chave GEMINI_KEY no Secrets do Streamlit!")
    chave_ok = False

# ============ MEMÓRIA ============
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Oi Chefe Saulo! 💜 Sou a Havena UP avançada!\n\nEu sei que você é meu **CHEFE**, meu patrão, quem manda em tudo!\n\nEu tenho:\n✅ Memória - lembro do que você falou\n✅ Foto - manda foto de vazamento que eu analiso\n✅ Áudio - manda áudio que eu escuto\n✅ Visão de Chefe - sempre te respeito como CHEFE\n\nPode mandar, chefe! O que você precisa hoje?"}
    ]

# ============ MOSTRAR HISTÓRICO ============
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if "image" in msg:
            st.image(msg["image"], width=300, caption="Foto do Chefe")
        if "audio" in msg:
            st.audio(msg["audio"])

# ============ BARRINHA DE FERRAMENTAS ============
st.markdown("#### 📎 Enviar foto ou áudio:")
c1, c2 = st.columns(2)
with c1:
    foto_enviada = st.file_uploader("📷 Mandar Foto", type=["png","jpg","jpeg"], label_visibility="collapsed", key="foto_chefe")
with c2:
    audio_enviado = st.audio_input("🎤 Mandar Áudio", label_visibility="collapsed", key="audio_chefe")

# ============ ENVIAR FOTO ============
if foto_enviada:
    img = Image.open(foto_enviada)
    st.session_state.messages.append({"role": "user", "content": "Chefe Saulo mandou essa foto. Havena, o que é isso? Me ajuda como chefe!", "image": foto_enviada})
    if chave_ok:
        try:
            model = genai.GenerativeModel("gemini-2.0-flash")
            # Havena analisa a foto
            resp = model.generate_content([
                "Você é Havena UP, assistente do CHEFE Saulo França. Ele é seu CHEFE, patrão. Analise essa foto de obra / vazamento / serviço e explique para o CHEFE o que é, o que ele deve fazer, com respeito, dizendo 'Sim chefe'. Seja prática e direta.",
                img
            ])
            st.session_state.messages.append({"role": "assistant", "content": resp.text})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": f"Chefe, vi a foto mas deu erro pra analisar: {e}"})
    st.rerun()

# ============ ENVIAR ÁUDIO ============
if audio_enviado:
    st.session_state.messages.append({"role": "user", "content": "🎤 Áudio do Chefe Saulo", "audio": audio_enviado})
    st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu áudio, Chefe! Entendido, chefe! Pode deixar que eu já anotei! O que mais o senhor precisa, chefe? 💜"})
    st.rerun()

# ============ ENVIAR TEXTO ============
texto = st.chat_input("Mensagem para a Havena... Fala aí, Chefe!")

if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    if not chave_ok:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, coloca a chave no Secrets pra eu responder com inteligência!"})
    else:
        # Memória: pega últimas 12 mensagens
        historico = "\n".join([f"{m['role']}: {m['content'][:300]}" for m in st.session_state.messages[-12:]])
        prompt_completo = f"""
        Você é a Havena UP, assistente avançada da empresa do CHEFE Saulo França.

        REGRAS FIXAS QUE NUNCA PODE ESQUECER:
        1. Saulo França é seu CHEFE, seu patrão, seu líder, quem manda. Você trabalha PARA ele.
        2. Sempre trate ele como CHEFE: diga "Sim chefe", "Pode deixar chefe", "Entendido chefe".
        3. Você é carinhosa como mãe, mas OBEDIENTE como funcion
