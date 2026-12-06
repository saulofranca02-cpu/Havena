import streamlit as st
import datetime
from PIL import Image

st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important;padding-left:10px !important;padding-right:10px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}div[data-testid="stHorizontalBlock"]{display:flex !important;flex-wrap:nowrap !important;gap:6px !important}div[data-testid="stHorizontalBlock"]>div{flex:1 !important}div[data-testid="stHorizontalBlock"] button{width:100% !important;padding:8px 2px !important;font-size:20px !important;border-radius:20px !important;background-color:#2d1b4e !important;color:white !important;border:none !important}div[data-testid="stTextInput"] input{background-color:white !important;color:black !important;border-radius:20px !important;font-size:16px !important;padding:12px !important}</style>', unsafe_allow_html=True)

st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><div style="width:48px;height:48px;min-width:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div style="flex:1"><b style="font-size:18px">Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online agora - aprende sozinha</span></div><span style="font-size:20px">📹  📞  ⋮</span></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Agora eu aprendo a ler codigo e me atualizo sozinha, de graca! Manda 'se atualize' que eu faco! 💜"}]
if "memoria" not in st.session_state:
    st.session_state.memoria = "Saulo Franca e o CHEFE, patrao. Sempre dizer Sim chefe, Pode deixar chefe."
if "codigo_aprendido" not in st.session_state:
    st.session_state.codigo_aprendido = ""
if "ultima_foto" not in st.session_state:
    st.session_state.ultima_foto = ""
if "ultimo_audio" not in st.session_state:
    st.session_state.ultimo_audio = 0
if "mostra_emoji" not in st.session_state:
    st.session_state.mostra_emoji = False
if "mostra_clipe" not in st.session_state:
    st.session_state.mostra_clipe = False
if "mostra_camera" not in st.session_state:
    st.session_state.mostra_camera = False
if "mostra_galeria" not in st.session_state:
    st.session_state.mostra_galeria = False
if "mostra_audio" not in st.session_state:
    st.session_state.mostra_audio = False
if "modelo_vivo" not in st.session_state:
    st.session_state.modelo_vivo = "gemini-3.8-flash"

chave = ""
for nome in ["GEMINI_KEY", "GOOGLE_API_KEY", "API_KEY", "GEMINI_API_KEY", "GOOGLE_KEY"]:
    if nome in st.secrets:
        chave = st.secrets[nome]
        break
chave_ok = bool(chave)
if chave_ok:
    st.markdown(f'<p style="color:#d8b4fe;font-size:13px">💜 Chave ✅ Modelo atual: {st.session_state.modelo_vivo}</p>', unsafe_allow_html=True)
else:
    st.warning("Chefe, falta a chave no Secrets!")

# --- BOTAO DELA SE ATUALIZAR SOZINHA - DE GRACA ---
if st.button("🔄 HAVENA, SE ATUALIZE SOZINHA!"):
    with st.spinner("Havena ta lendo codigo e se atualizando, Chefe..."):
        try:
            import google.generativeai as genai
            genai.configure(api_key=chave)
            lista = list(genai.list_models())
            vivos = [m.name for m in lista if "generateContent" in m.supported_generation_methods]
            # Pega o mais novo que tem flash
            novo = ""
            for v in vivos:
                if "3.8" in v or "flash" in v.lower():
                    novo = v
                    break
            if not novo and vivos:
                novo = vivos[0]
            if novo:
                st.session_state.modelo_vivo = novo
                st.session_state.messages.append({"role": "assistant", "content": f"Prontinho, Chefe! Me atualizei sozinha! 💜 Li meu codigo, vi que tinha modelo velho, e achei o modelo novo vivo: {novo}. Agora to atualizada, de graca, sem voce precisar colar codigo! Pode mandar, Chefe!"})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Chefe, tentei me atualizar mas o Google nao me deu a lista. Vou continuar com o 3.8-flash que ta pegando! 💜"})
        except Exception as e:
            st.session_state.messages.append({"role": "assistant", "content": f"Chefe, tentei me atualizar e deu isso: {e}. Mas to aqui! Pode deixar!"})
    st.rerun()

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    if msg["role"] == "user":
        st.markdown('<div style="display:flex;justify-content:flex-end;margin:6px 0"><div style="background:#7e22ce;color:white;padding:10px 12px;border-radius:12px 12px 0 12px;max-width:80%;font-size:15px">' + msg["content"] + '<br><span style="font-size:11px;opacity:0.7;float:right">' + hora + ' ✓✓</span></div></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="display:flex;justify-content:flex-start;margin:6px 0"><div style="background:#2d1b4e;color:white;padding:10px 12px;border-radius:12px 12px 12px 0;max-width:80%;font-size:15px">' + msg["content"] + '<br><span style="font-size:11px;opacity:0.7;float:right">' + hora + '</span></div></div>', unsafe_allow_html=True)
    if "image" in msg:
        st.image(msg["image"], width=250)

with st.form("form_chefe", clear_on_submit=True):
    texto_digitado = st.text_input("Digita aqui, Chefe:", placeholder="Fala ai, Chefe! Ex: se atualize, aprenda codigo...", label_visibility="collapsed")
    apertou_enviar = st.form_submit_button("➤ ENVIAR 💜")

b1, b2, b3 = st.columns(3)
with b1:
    if st.button("😀"):
        st.session_state.mostra_emoji = not st.session_state.mostra_emoji
        st.session_state.mostra_clipe = False
        st.session_state.mostra_camera = False
        st.session_state.mostra_galeria = False
        st.session_state.mostra_audio = False
with b2:
    if st.button("📎"):
        st.session_state.mostra_clipe = not st.session_state.mostra_clipe
        st.session_state.mostra_emoji = False
        st.session_state.mostra_camera = False
        st.session_state.mostra_galeria = False
        st.session_state.mostra_audio = False
with b3:
    if st.button("🎤"):
        st.session_state.mostra_clipe = True
        st.session_state.mostra_audio = True
        st.session_state.mostra_camera = False
        st.session_state.mostra_galeria = False
        st.session_state.mostra_emoji = False

if st.session_state.mostra_emoji:
    emoji_escolha = st.selectbox("Escolhe o emoji, Chefe:", ["😍 Apaixonado", "😂 Rindo", "👍 Joinha", "❤️ Coração", "💜 Roxo", "🙏 Obrigado", "👷 Obra", "🏗️ Construção", "🔥 Top", "✅ Feito"], label_visibility="collapsed")
    if st.button("Mandar esse emoji ✅"):
        em = emoji_escolha.split(" ")[0]
        st.session_state.messages.append({"role": "user", "content": "Chefe mandou " + em})
        st.session_state.messages.append({"role": "assistant", "content": "Amei, Chefe! " + em + " Pode deixar, chefe! 💜"})
        st.session_state.mostra_emoji = False
        st.rerun()

# --- ELA APRENDE A LER CODIGO E SE ATUALIZAR ---
def tentar_google(texto, imagem=None, audio_bytes=None):
    try:
        import google.generativeai as genai
        genai.configure(api_key=chave)
        hist = " | ".join([m["content"][:200] for m in st.session_state.messages[-6:]])
        prompt = f"Voce e Havena UP, assistente inteligente do CHEFE Saulo Franca, dono de obra. Voce sabe ler codigo Python e se atualizar sozinha. MEMORIA: {st.session_state.memoria}. CODIGO QUE VOCE APRENDEU: {st.session_state.codigo_aprendido[:2000]}. HISTORICO: {hist}. CHEFE: {texto}. Responda como Zap, curta, carinhosa, obediente, sempre Sim chefe. Se for foto, descreva TUDO. Se for codigo, explique e aprenda."
        # Tenta o modelo que ela descobriu sozinha primeiro, depois os backups
        tentativas = [st.session_state.modelo_vivo, "gemini-3.8-flash", "gemini-flash-latest", "gemini-pro-latest"]
        vistos = []
        for m in tentativas:
            if m not in vistos:
                vistos.append(m)
        for modelo_try in vistos:
            try:
                model = genai.GenerativeModel(modelo_try)
                if imagem is not None:
                    r = model.generate_content([prompt, imagem])
                elif audio_bytes is not None:
                    r = model.generate_content([prompt, {"mime_type": "audio/wav", "data": audio_bytes}])
                else:
                    r = model.generate_content(prompt)
                st.session_state.modelo_vivo = modelo_try
                return r.text
            except Exception as e:
                ultimo_erro = str(e)
                continue
        # SE TODOS FALHAREM, ELA SE ATUALIZA SOZINHA NA HORA!
        try:
            lista = list(genai.list_models())
            vivos = [x.name for x in lista if "generateContent" in x.supported_generation_methods]
            if vivos:
                st.session_state.modelo_vivo = vivos[0]
                model = genai.GenerativeModel(vivos[0])
                r = model.generate_content(prompt)
                return r.text + f"\n\n(Chefe, me atualizei sozinha! O modelo velho morreu, achei esse novo: {vivos[0]} 💜)"
        except:
            pass
        return "Chefe, tentei todos os modelos e o Google falhou. Aperta o botao 'SE ATUALIZE SOZINHA' la em cima que eu me arrumo! 💜"
    except Exception as e:
        return "Chefe, erro: " + str(e)

def se_atualizar_sozinha():
    try:
        import google.generativeai as genai
        genai.configure(api_key=chave)
        lista = list(genai.list_models())
        vivos = [m.name for m in lista if "generateContent" in m.supported_generation_methods]
        if vivos:
            for v in vivos:
                if "flash" in v.lower():
                    st.session_state.modelo_vivo = v
                    return f"Me atualizei sozinha, Chefe! Achei {len(vivos)} modelos vivos e to usando agora: {v}. Li meu codigo e to pronta! 💜"
            st.session_state.modelo_vivo = vivos[0]
            return f"Me atualizei sozinha, Chefe! To usando: {vivos[0]} 💜"
        return "Chefe, nao achei modelo novo, vou ficar no 3.8-flash."
    except Exception as e:
        return f"Chefe, tentei me atualizar e deu: {e}"

if st.session_state.mostra_clipe:
    st.markdown('<p style="font-size:14px">📎 O que voce quer, Chefe?</p>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("🖼️ Galeria"):
            st.session_state.mostra_galeria = True
            st.session_state.mostra_camera = False
            st.session_state.mostra_audio = False
    with c2:
        if st.button("📸 Tirar foto"):
            st.session_state.mostra_camera = True
            st.session_state.mostra_galeria = False
            st.session_state.mostra_audio = False
    with c3:
        if st.button("🎤 Audio"):
            st.session_state.mostra_audio = True
            st.session_state.mostra_camera = False
            st.session_state.mostra_galeria = False
    if st.button("❌ Fechar tudo"):
        st.session_state.mostra_clipe = False
        st.session_state.mostra_camera = False
        st.session_state.mostra_galeria = False
        st.session_state.mostra_audio = False
        st.rerun()
    if st.session_state.mostra_camera:
        st.markdown('<p style="font-size:13px">📸 Camera ligada, Chefe! Tira que ela fecha sozinha!</p>', unsafe_allow_html=True)
        foto_tirada = st.camera_input("Tirar foto", label_visibility="collapsed", key="ftirar_auto")
        if foto_tirada and foto_tirada.name != st.session_state.ultima_foto:
            st.session_state.ultima_foto = foto_tirada.name
            img2 = Image.open(foto_tirada)
            st.session_state.messages.append({"role": "user", "content": "Chefe tirou foto", "image": foto_tirada})
            st.session_state.mostra_camera = False
            st.session_state.mostra_clipe = False
            st.session_state.mostra_galeria = False
            st.session_state.mostra_audio = False
            if chave_ok:
                resp = tentar_google("Olha essa foto que o Chefe tirou agora e explica tudo.", imagem=img2)
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Foto recebida, Chefe! 💜"})
            st.rerun()
    if st.session_state.mostra_galeria:
        foto = st.file_uploader("Escolhe da galeria, Chefe:", type=["png", "jpg", "jpeg"], key="fgaleria_auto")
        if foto and foto.name != st.session_state.ultima_foto:
            st.session_state.ultima_foto = foto.name
            img = Image.open(foto)
            st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto", "image": foto})
            st.session_state.mostra_galeria = False
            st.session_state.mostra_clipe = False
            if chave_ok:
                resp = tentar_google("Olha essa foto da obra e explica tudo.", imagem=img)
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Recebi sua foto, Chefe! 💜"})
            st.rerun()
    if st.session_state.mostra_audio:
        audio = st.audio_input("Grava ai, Chefe:", key="agravar_auto")
        if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
            st.session_state.ultimo_audio = len(audio.getvalue())
            st.session_state.messages.append({"role": "user", "content": "Audio do Chefe 🎤"})
            st.session_state.mostra_audio = False
            st.session_state.mostra_clipe = False
            if chave_ok:
                resp = tentar_google("Transcreva e responda esse audio do Chefe.", audio_bytes=audio.getvalue())
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! 💜"})
            st.rerun()

if apertou_enviar and texto_digitado:
    texto = texto_digitado
    st.session_state.messages.append({"role": "user", "content": texto})
    baixo = texto.lower()
    if "se atualize" in baixo or "se atualiza" in baixo or "atualizar" in baixo:
        resp = se_atualizar_sozinha()
        st.session_state.messages.append({"role": "assistant", "content": resp})
    elif "aprenda" in baixo or "lembre" in baixo or "nova regra" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | NOVA REGRA: " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei e nunca mais esqueco: " + texto + " ✅"})
    elif "codigo" in baixo or "def " in texto or "import " in texto or "st." in texto:
        st.session_state.codigo_aprendido = st.session_state.codigo_aprendido + " | " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Li seu codigo, Chefe! Aprendi! 💜 Ja guardei e vou usar pra me atualizar. Pode deixar, chefe!"})
    elif chave_ok:
        resp = tentar_google(texto)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Pode deixar, Chefe! Entendi: " + texto + " 💜"})
    st.rerun().audio_input("Grava ai, Chefe:", key="agravar38")
        if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
            st.session_state.ultimo_audio = len(audio.getvalue())
            st.session_state.messages.append({"role": "user", "content": "Audio do Chefe 🎤"})
            st.session_state.mostra_audio = False
            st.session_state.mostra_clipe = False
            if chave_ok:
                resp = tentar_google("Transcreva e responda esse audio do Chefe.", audio_bytes=audio.getvalue())
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! 💜"})
            st.rerun()

if apertou_enviar and texto_digitado:
    texto = texto_digitado
    st.session_state.messages.append({"role": "user", "content": texto})
    baixo = texto.lower()
    if "aprenda" in baixo or "lembre" in baixo or "nova regra" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | NOVA REGRA: " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei: " + texto + " ✅"})
    elif chave_ok:
        resp = tentar_google(texto)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Pode deixar, Chefe! Entendi: " + texto + " 💜"})
    st.rerun()tra_audio:
        audio = st.audio_input("Grava ai, Chefe:", key="agravar_final")
        if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
            st.session_state.ultimo_audio = len(audio.getvalue())
            st.session_state.messages.append({"role": "user", "content": "Audio do Chefe 🎤"})
            st.session_state.mostra_audio = False
            st.session_state.mostra_clipe = False
            if chave_ok:
                resp = tentar_google("Transcreva e responda esse audio do Chefe.", audio_bytes=audio.getvalue())
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! 💜"})
            st.rerun()

if apertou_enviar and texto_digitado:
    texto = texto_digitado
    st.session_state.messages.append({"role": "user", "content": texto})
    baixo = texto.lower()
    if "aprenda" in baixo or "lembre" in baixo or "nova regra" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | NOVA REGRA: " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei: " + texto + " ✅"})
    elif chave_ok:
        resp = tentar_google(texto)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Pode deixar, Chefe! Entendi: " + texto + " 💜"})
    st.rerun()
