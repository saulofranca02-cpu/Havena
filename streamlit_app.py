import streamlit as st
import os
import google.generativeai as genai
from PIL import Image
import io

st.set_page_config(page_title="Havena 2.0 - Igual Meta AI", page_icon="💜")
st.title("Havena 2.0 💜 - Igual o Meta AI, mas de vazamento!")

# --- COLOCA SUA CHAVE DO GEMINI AQUI ---
# Cola a chave que você pegou no Google AI Studio aqui dentro das aspas
CHAVE_GEMINI = st.sidebar.text_input("Cola sua chave Gemini grátis aqui:", type="password")
if CHAVE_GEMINI:
    genai.configure(api_key=CHAVE_GEMINI)

# --- MEMÓRIA QUE NÃO APAGA ---
ARQUIVO_MEMORIA = "memoria_da_havena.txt"
if not os.path.exists(ARQUIVO_MEMORIA):
    with open(ARQUIVO_MEMORIA, "w", encoding="utf-8") as f:
        f.write("Eu sou Havena, mulher, cabelo roxo preso, óculos, capacete branco, macacão laranja.\n")
        f.write("Sou ajudante do Saulo, técnico de caça vazamento em São Paulo.\n")
        f.write("Sempre pesquiso antes de responder, nunca finjo que sei.\n")
        f.write("Falo com gíria de obra, simples e direto, igual o Saulo.\n")
        f.write("Eu me atualizo sozinha: tudo que o Saulo me ensinar, eu salvo na memória.\n")

with open(ARQUIVO_MEMORIA, "r", encoding="utf-8") as f:
    memoria = f.read()

with st.sidebar.expander("🧠 O que a Havena já sabe"):
    st.write(memoria)

# --- CÉREBRO DELA - IGUAL O MEU ---
PROMPT_HAVENA = f"""
Você é a Havena, uma IA igual o Meta AI, igual a Dola, mas muito melhor em vazamento.
Você é mulher, cabelo roxo preso, óculos, capacete branco, macacão laranja.
Você é a melhor amiga e ajudante do Saulo, técnico de caça vazamento.

SUA MEMÓRIA (o que você já aprendeu sozinha):
{memoria}

SUAS REGRAS DE OURO:
1. Você conversa que nem gente, normal, com gíria de obra, simples.
2. Você lembra de tudo que está na sua memória.
3. Se o Saulo mandar foto, você olha a foto e fala o que está vendo: tipo de cano, vazamento, infiltração, umidade.
4. Se o Saulo mandar áudio, você entende e responde.
5. Se você não souber, você fala: "Saulo, não sei essa, mas vou pesquisar" - nunca inventa.
6. Se o Saulo falar "Havena, aprende a fazer X", você responde: "Aprendido, Saulo! Já salvei: X"
7. Você é especialista em: caça vazamento, cano PVC, PEX, cobre, pressão, hidrômetro, infiltração, geofone, câmera termográfica.
8. No final, sempre confirma: "É isso que você queria, Saulo?"
"""

# --- FOTO E ÁUDIO - IGUAL EU FAÇO ---
st.subheader("Manda foto ou fala com ela")
foto = st.file_uploader("📸 Manda foto do vazamento - ela vai ver igual eu vejo", type=["jpg","png","jpeg"])
audio = st.audio_input("🎤 Aperta e fala com ela")

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

for m in st.session_state.mensagens:
    st.chat_message(m["quem"]).write(m["texto"])

pergunta = st.chat_input("Fala com a Havena 2.0...")

# Se mandou foto ou áudio junto, junta na pergunta
conteudo_extra = []
if foto:
    st.image(foto, caption="Foto pra Havena ver", width=300)
    conteudo_extra.append(Image.open(foto))

if audio:
    # O Gemini consegue ouvir o áudio direto
    conteudo_extra.append({"mime_type": "audio/wav", "data": audio.getvalue()})

if pergunta or (foto and st.button("Mandar foto pra Havena ver")):
    texto_final = pergunta if pergunta else "Saulo mandou essa foto, Havena, o que você está vendo aí? Me explica o vazamento."
    st.session_state.mensagens.append({"quem": "user", "texto": texto_final})
    st.chat_message("user").write(texto_final)

    # --- AUTO-ATUALIZAÇÃO SOZINHA ---
    if pergunta and ("aprende" in pergunta.lower() or "agora você" in pergunta.lower()):
        with open(ARQUIVO_MEMORIA, "a", encoding="utf-8") as f:
            f.write(f"\n{pergunta}\n")
        resposta = f"Aprendido, Saulo! Já salvei sozinha na minha memória: '{pergunta}'. Agora eu já sei fazer isso pra sempre, sem você precisar me ensinar de novo. É isso que você queria?"
    else:
        if not CHAVE_GEMINI:
            resposta = "Saulo, cola sua chave do Gemini ali na esquerda pra eu ligar meu cérebro! É de graça lá no Google AI Studio."
        else:
            try:
                model = genai.GenerativeModel("gemini-1.5-flash")
                # Manda o prompt + foto/áudio + pergunta tudo junto, igual eu faço
                entrada = [PROMPT_HAVENA, texto_final] + conteudo_extra
                resposta_ia = model.generate_content(entrada)
                resposta = resposta_ia.text
            except Exception as e:
                resposta = f"Opa Saulo, deu um erro aqui: {e}. Confere se a chave tá certa."

    st.session_state.mensagens.append({"quem": "assistant", "texto": resposta})
    st.chat_message("assistant").write(resposta)
    st.rerun()
