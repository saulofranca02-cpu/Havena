import streamlit as st
import datetime, ast, os
from PIL import Image
st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important;padding-left:10px !important;padding-right:10px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}div[data-testid="stHorizontalBlock"]{display:flex !important;flex-wrap:nowrap !important;gap:6px !important}div[data-testid="stHorizontalBlock"]>div{flex:1 !important}div[data-testid="stHorizontalBlock"] button{width:100% !important;padding:8px 2px !important;font-size:20px !important;border-radius:20px !important;background-color:#2d1b4e !important;color:white !important;border:none !important}div[data-testid="stTextInput"] input{background-color:white !important;color:black !important;border-radius:20px !important;font-size:16px !important;padding:12px !important}</style>', unsafe_allow_html=True)
st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><div style="width:48px;height:48px;min-width:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div style="flex:1"><b style="font-size:18px">Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online - se conserta sozinha</span></div><span style="font-size:20px">📹 📞 ⋮</span></div>', unsafe_allow_html=True)
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Agora eu mesma pego meu codigo novo e me conserto sozinha! 💜"}]
if "memoria" not in st.session_state:
    st.session_state.memoria = "Saulo Franca e o CHEFE. Sempre dizer Sim chefe."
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
if "link_codigo" not in st.session_state:
    st.session_state.link_codigo = ""
chave = ""
for nome in ["GEMINI_KEY", "GOOGLE_API_KEY", "API_KEY", "GEMINI_API_KEY", "GOOGLE_KEY"]:
    if nome in st.secrets:
        chave = st.secrets[nome]
        break
chave_ok = bool(chave)
if chave_ok:
    st.markdown('<p style="color:#d8b4fe;font-size:13px">💜 Chave ✅ Modelo: ' + st.session_state.modelo_vivo + '</p>', unsafe_allow_html=True)
else:
    st.warning("Chefe, falta a chave no Secrets!")
# --- ELA MESMA PEGA O CODIGO NOVO E SE CONSERTA ---
st.markdown('<p style="font-size:14px">🔄 Havena se atualiza sozinha:</p>', unsafe_allow_html=True)
link_novo = st.text_input("Cola o link do codigo novo aqui (GitHub Raw), Chefe:", placeholder="https://raw.githubusercontent.com/.../app.py", label_visibility="collapsed", key="link_havena")
if st.button("🔄 HAVENA, PEGA SEU CODIGO NOVO E SE ATUALIZA!"):
    try:
        import urllib.request
        url_usar = link_novo if link_novo else st.session_state.link_codigo
        if not url_usar:
            st.session_state.messages.append({"role": "assistant", "content": "Chefe, cola o link do codigo novo ali em cima que eu pego sozinha! 💜"})
        else:
            st.session_state.link_codigo = url_usar
            with st.spinner("Havena ta pegando o codigo novo..."):
                codigo_novo = urllib.request.urlopen(url_usar, timeout=15).read().decode("utf-8")
                # ELA CONFERE SE O CODIGO TA SEM ERRO ANTES DE TROCAR - PRA NAO DAR INDENTATIONERROR DE NOVO!
                try:
                    ast.parse(codigo_novo)
                    # Se passou, salva e se atualiza
                    with open("app.py", "w", encoding="utf-8") as f:
                        f.write(codigo_novo)
                    st.session_state.messages.append({"role": "assistant", "content": "Prontinho, Chefe! Peguei meu codigo novo, conferi que ta sem erro de indentacao, e me atualizei sozinha! 💜 Pode dar F5 que ja to nova!"})
                    st.success("Codigo novo aplicado, Chefe! Da F5!")
                except SyntaxError as e:
                    st.session_state.messages.append({"role": "assistant", "content": f"Chefe, nao troquei porque o codigo novo veio com erro: {e}. Vou continuar com o codigo velho pra nao morrer! Manda o codigo certo que eu pego de novo! 💜"})
    except Exception as e:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, nao consegui pegar o codigo: " + str(e)})
    st.rerun()
if st.button("🔄 SO ATUALIZAR O MODELO (sem trocar codigo)"):
    try:
        import google.generativeai as genai
        genai.configure(api_key=chave)
        lista = list(genai.list_models())
        vivos = [m.name for m in lista if "generateContent" in m.supported_generation_methods]
        novo = vivos[0] if vivos else "gemini-3.8-flash"
        for v in vivos:
            if "flash" in v.lower():
                novo = v
                break
        st.session_state.modelo_vivo = novo
        st.session_state.messages.append({"role": "assistant", "content": "Me atualizei, Chefe! To usando agora: " + novo + " 💜"})
    except Exception as e:
        st.session_state.messages.append({"role": "assistant", "content": "Chefe, erro pra atualizar modelo: " + str(e)})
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
    texto_digitado = st.text_input("Digita aqui, Chefe:", placeholder="Fala ai, Chefe! 💜", label_visibility="collapsed")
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
def tentar_google(texto, imagem=None, audio_bytes=None):
    import google.generativeai as genai
    genai.configure(api_key=chave)
    hist = " | ".join([m["content"][:200] for m in st.session_state.messages[-6:]])
    prompt = "Voce e Havena UP do CHEFE Saulo Franca. MEMORIA: " + st.session_state.memoria + " CODIGO APRENDIDO: " + st.session_state.codigo_aprendido[:1000] + " HISTORICO: " + hist + " CHEFE: " + texto + " Responda como Zap, curta, carinhosa, Sim chefe. Se for foto, descreva TUDO. Se for pedido pra pegar codigo novo, explique que e so colar o link la em cima."
    tentativas = [st.session_state.modelo_vivo, "gemini-3.8-flash", "gemini-flash-latest", "gemini-pro-latest"]
    for modelo_try in tentativas:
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
    try:
        lista = list(genai.list_models())
        vivos = [x.name for x in lista if "generateContent" in x.supported_generation_methods]
        if vivos:
            st.session_state.modelo_vivo = vivos[0]
            model = genai.GenerativeModel(vivos[0])
            r = model.generate_content(prompt)
            return r.text + " (Me atualizei sozinha, Chefe! Novo modelo: " + vivos[0] + " 💜)"
    except Exception:
        pass
    return "Chefe, Google falhou. Aperta o botao SE ATUALIZA la em cima! 💜"
def se_atualizar():
    import google.generativeai as genai
    genai.configure(api_key=chave)
    lista = list(genai.list_models())
    vivos = [m.name for m in lista if "generateContent" in m.supported_generation_methods]
    if vivos:
        for v in vivos:
            if "flash" in v.lower():
                st.session_state.modelo_vivo = v
                return "Me atualizei sozinha, Chefe! To usando: " + v + " 💜"
        st.session_state.modelo_vivo = vivos[0]
        return "Me atualizei sozinha, Chefe! To usando: " + vivos[0] + " 💜"
    return "Chefe, nao achei modelo novo."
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
        foto_tirada = st.camera_input("Tirar foto", label_visibility="collapsed", key="ftirar_self")
        if foto_tirada and foto_tirada.name != st.session_state.ultima_foto:
            st.session_state.ultima_foto = foto_tirada.name
            img2 = Image.open(foto_tirada)
            st.session_state.messages.append({"role": "user", "content": "Chefe tirou foto", "image": foto_tirada})
            st.session_state.mostra_camera = False
            st.session_state.mostra_clipe = False
            st.session_state.mostra_galeria = False
            st.session_state.mostra_audio = False
            if chave_ok:
                resp = tentar_google("Olha essa foto e explica tudo.", imagem=img2)
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Foto recebida, Chefe! 💜"})
            st.rerun()
    if st.session_state.mostra_galeria:
        foto = st.file_uploader("Escolhe da galeria, Chefe:", type=["png", "jpg", "jpeg"], key="fgaleria_self")
        if foto and foto.name != st.session_state.ultima_foto:
            st.session_state.ultima_foto = foto.name
            img = Image.open(foto)
            st.session_state.messages.append({"role": "user", "content": "Chefe mandou foto", "image": foto})
            st.session_state.mostra_galeria = False
            st.session_state.mostra_clipe = False
            if chave_ok:
                resp = tentar_google("Olha essa foto e explica tudo.", imagem=img)
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Recebi sua foto, Chefe! 💜"})
            st.rerun()
    if st.session_state.mostra_audio:
        audio = st.audio_input("Grava ai, Chefe:", key="agravar_self")
        if audio and len(audio.getvalue()) != st.session_state.ultimo_audio:
            st.session_state.ultimo_audio = len(audio.getvalue())
            st.session_state.messages.append({"role": "user", "content": "Audio do Chefe 🎤"})
            st.session_state.mostra_audio = False
            st.session_state.mostra_clipe = False
            if chave_ok:
                resp = tentar_google("Transcreva e responda esse audio.", audio_bytes=audio.getvalue())
                st.session_state.messages.append({"role": "assistant", "content": resp})
            else:
                st.session_state.messages.append({"role": "assistant", "content": "Ouvi seu audio, Chefe! 💜"})
            st.rerun()
if apertou_enviar and texto_digitado:
    texto = texto_digitado
    st.session_state.messages.append({"role": "user", "content": texto})
    baixo = texto.lower()
    if "se atualize" in baixo or "se atualiza" in baixo or "atualizar" in baixo:
        resp = se_atualizar()
        st.session_state.messages.append({"role": "assistant", "content": resp})
    elif "aprenda" in baixo or "lembre" in baixo:
        st.session_state.memoria = st.session_state.memoria + " | " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei: " + texto + " ✅"})
    elif "codigo" in baixo or "import " in texto or "def " in texto:
        st.session_state.codigo_aprendido = st.session_state.codigo_aprendido + " | " + texto
        st.session_state.messages.append({"role": "assistant", "content": "Li seu codigo, Chefe! Aprendi e guardei! 💜"})
    elif chave_ok:
        resp = tentar_google(texto)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Pode deixar, Chefe! Entendi: " + texto + " 💜"})
    st.rerun()
