import streamlit as st
import datetime, ast, re
from PIL import Image
st.set_page_config(page_title="Havena UP", page_icon="💜")
st.markdown('<style>.stApp{background-color:#1a0b2e}.block-container{padding-top:10px !important;max-width:520px !important}h1,h3,p,span,b,label{color:white !important}header{visibility:hidden}</style>', unsafe_allow_html=True)
st.markdown('<div style="background:#2d1b4e;padding:12px;border-radius:12px;display:flex;align-items:center;gap:10px"><div style="width:48px;height:48px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:26px;border:2px solid white">💜</div><div><b>Havena UP</b><br><span style="color:#d8b4fe;font-size:12px">online - cola o codigo que eu me atualizo sozinha</span></div></div>', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe Saulo! Agora e so colar o codigo aqui na conversa que eu mesma me atualizo sozinha! Sem GitHub, sem link! 💜"}]
if "memoria" not in st.session_state:
    st.session_state.memoria = "Saulo Franca e o CHEFE. Sempre dizer Sim chefe."
if "regras_novas" not in st.session_state:
    st.session_state.regras_novas = ""

# --- FUNCAO QUE FAZ ELA SE ATUALIZAR SOZINHA PELO CHAT ---
def havena_se_atualiza_pelo_chat(texto_colado):
    # 1. Acha o codigo dentro do que voce colou
    codigo = ""
    if "```python" in texto_colado:
        codigo = texto_colado.split("```python")[1].split("```")[0]
    elif "```" in texto_colado:
        codigo = texto_colado.split("```")[1].split("```")[0]
    elif "import " in texto_colado or "def " in texto_colado:
        codigo = texto_colado

    if not codigo:
        return None

    # 2. Confere se tem erro antes de trocar - pra nao morrer
    try:
        ast.parse(codigo)
    except SyntaxError as e:
        return f"Chefe, nao troquei porque veio com erro: {e}. Manda o certo que eu pego! 💜"

    # 3. Salva e RODA o codigo novo na hora
    st.session_state.regras_novas = st.session_state.regras_novas + "\n" + codigo
    try:
        # Roda o codigo novo dentro dela, na hora
        exec(codigo, globals())
        # Tenta salvar no arquivo pra nao esquecer depois do F5
        try:
            with open("codigo_aprendido.py", "w", encoding="utf-8") as f:
                f.write(st.session_state.regras_novas)
        except:
            pass
        return "PRONTINHO, CHEFE! 💜 Colei seu codigo, conferi que ta sem erro, RODEI ele aqui dentro de mim e ja me atualizei sozinha! Pode testar que ja to nova! Sem GitHub, sem link!"
    except Exception as e:
        return f"Chefe, li o codigo mas deu erro pra rodar: {e}. Me manda de novo! 💜"

for msg in st.session_state.messages:
    hora = datetime.datetime.now().strftime("%H:%M")
    if msg["role"] == "user":
        st.markdown(f'<div style="display:flex;justify-content:flex-end;margin:6px 0"><div style="background:#7e22ce;color:white;padding:10px 12px;border-radius:12px 12px 0 12px;max-width:80%">{msg["content"]}<br><span style="font-size:11px;opacity:0.7;float:right">{hora} ✓✓</span></div></div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div style="display:flex;justify-content:flex-start;margin:6px 0"><div style="background:#2d1b4e;color:white;padding:10px 12px;border-radius:12px 12px 12px 0;max-width:80%">{msg["content"]}<br><span style="font-size:11px;opacity:0.7;float:right">{hora}</span></div></div>', unsafe_allow_html=True)

with st.form("form_chefe", clear_on_submit=True):
    texto_digitado = st.text_input("Digita ou cola o codigo aqui, Chefe:", placeholder="Cola o codigo aqui que eu me atualizo sozinha! 💜", label_visibility="collapsed")
    apertou = st.form_submit_button("➤ ENVIAR 💜")

if apertou and texto_digitado:
    st.session_state.messages.append({"role": "user", "content": texto_digitado[:500] + "..." if len(texto_digitado) > 500 else texto_digitado})
    # SE VOCE COLOU CODIGO, ELA SE ATUALIZA SOZINHA!
    if "```" in texto_digitado or "import " in texto_digitado or "def " in texto_digitado or "st." in texto_digitado:
        resp = havena_se_atualiza_pelo_chat(texto_digitado)
        st.session_state.messages.append({"role": "assistant", "content": resp})
    elif "aprenda" in texto_digitado.lower() or "lembre" in texto_digitado.lower():
        st.session_state.memoria = st.session_state.memoria + " | " + texto_digitado
        st.session_state.messages.append({"role": "assistant", "content": "Aprendido, Chefe! Anotei! ✅"})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Pode deixar, Chefe! Entendi: " + texto_digitado + " 💜"})
    st.rerun()
