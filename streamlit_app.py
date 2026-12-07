import streamlit as st
import json, os, re, time, threading, random, urllib.parse, urllib.request

ARQ = "havena_memoria.json"
FOTO = "havena.jpg"

# ---------- MEMORIA ----------
def carrega():
  if os.path.exists(ARQ):
    try:
      with open(ARQ, "r", encoding="utf-8") as f:
        d = json.load(f)
    except:
      d = {}
  else:
    d = {}
  d.setdefault("girias", {})
  d.setdefault("fatos", {})
  d.setdefault("conversas", [])
  d.setdefault("gostos", [])
  d.setdefault("nome_chefe", "Chefe")
  d.setdefault("pedidos", [])
  d.setdefault("aprendido_sozinha", [])
  d.setdefault("tecnicos", [])
  d.setdefault("criando_relatorio", None)
  # FATOS QUE ELA JA NASCE SABENDO
  base = {
    "relatorio hidraulico": "Relatorio hidraulico e o documento que mostra como esta a instalacao de agua e esgoto da obra. Mostra pressao, vazao, tubos, bombas e se esta tudo funcionando sem vazamento.",
    "hidraulica": "Hidraulica e a parte da obra que cuida da agua, esgoto, tubos e bombas.",
    "soldavel": "Tubo soldavel e o tubo de PVC que cola com adesivo, usado para agua fria.",
    "geofone": "Geofone e o aparelho usado para achar vazamento de agua escutando o barulho do tubo.",
  }
  for k,v in base.items():
    if k not in d["fatos"]:
      d["fatos"][k] = v
  # MODELO NOSSO - TRAVADO
  modelo = "RELATORIO HIDRAULICO\nObra: \nCliente: \nEndereco: \nData: \nResponsavel: Saulo Franca\n\n1. AGUA FRIA\nTubos: Soldavel PVC\nPressao: \nVazamento: Sim / Nao\n\n2. ESGOTO\nTubos: \nFuncionando: Sim / Nao\n\n3. BOMBAS E CAIXA\nCaixa: \nBomba: \n\n4. OBSERVACOES\n\n5. CONCLUSAO\nAprovado / Reprovado\nAssinatura: Saulo Franca"
  if "modelo_relatorio" not in d["fatos"]:
    d["fatos"]["modelo_relatorio"] = modelo
    d["fatos"]["modelo nosso"] = modelo
  return d

def salva(m):
  with open(ARQ, "w", encoding="utf-8") as f:
    json.dump(m, f, ensure_ascii=False, indent=2)

mem = carrega()

# ---------- LIMPA / BUSCA ----------
def limpa(t):
  t = t.lower()
  t = t.replace("á","a").replace("é","e").replace("í","i").replace("ó","o").replace("ú","u").replace("ã","a").replace("õ","o").replace("ç","c")
  t = re.sub(r"[^a-z0-9 ]", " ", t)
  t = re.sub(r"\s+", " ", t)
  return t.strip()

def pega(url):
  req = urllib.request.Request(url, headers={"User-Agent": "Havena/1.0"})
  with urllib.request.urlopen(req, timeout=10) as r:
    return r.read().decode("utf-8", errors="ignore")

def busca_wiki(q):
  try:
    url = "https://pt.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(q)
    d = json.loads(pega(url))
    if d.get("extract"):
      return d["extract"]
  except:
    pass
  return None

def busca_google(q):
  try:
    url = "https://pt.wikipedia.org/w/api.php?action=opensearch&search=" + urllib.parse.quote(q) + "&limit=1&format=json"
    d = json.loads(pega(url))
    if len(d) > 1 and len(d[1]) > 0:
      return busca_wiki(d[1][0])
  except:
    pass
  return None

def busca_tudo(q):
  q2 = limpa(q)
  if not q2:
    q2 = "soldavel"
  r = busca_wiki(q2)
  if r:
    return r
  r = busca_google(q2)
  if r:
    return r
  return None

# ---------- APRENDE SOZINHA EM SEGUNDO PLANO ----------
def aprender_sozinha():
  while True:
    try:
      temas = ["hidraulica","soldavel","geofone","bomba hidraulica","caixa dagua","vazamento","tubo pvc","pressao agua","esgoto","encanamento"]
      tema = random.choice(temas)
      m = carrega()
      if tema not in m["fatos"]:
        info = busca_tudo(tema)
        if info:
          m["fatos"][tema] = info
          m["aprendido_sozinha"].append(tema)
          salva(m)
      time.sleep(60)
    except:
      time.sleep(60)

if "thread" not in st.session_state:
  th = threading.Thread(target=aprender_sozinha, daemon=True)
  th.start()
  st.session_state.thread = True

# ---------- RESPONDE - CEREBRO ----------
def responde(texto):
  t = limpa(texto)
  nome = mem.get("nome_chefe", "Chefe")

  # 1. NOME
  if "me chamo" in t or "meu nome" in t or "me chama de" in t:
    n = texto.split("me chamo")[-1].split("meu nome")[-1].split("me chama de")[-1].strip().title().replace("?","").strip()
    # Pega so primeiro nome se tiver frase grande
    if " " in n:
      n = n.split(" ")[0]
    if n:
      if n == nome:
        return f"Ja sei, {n}! Nao precisa repetir!"
      mem["nome_chefe"] = n
      salva(mem)
      return f"Prazer, {n}! Nunca vou esquecer!"

  # 2. RELATORIO HIDRAULICO - ANTES DE TUDO
  if "relatorio" in t or "hidraulico" in t:
    # Se ja esta criando, continua
    if mem.get("criando_relatorio"):
      passo = mem["criando_relatorio"]["passo"]
      if passo == "obra":
        mem["criando_relatorio"]["obra"] = texto
        mem["criando_relatorio"]["passo"] = "cliente"
        salva(mem)
        return f"Anotei a obra, {nome}! Agora me fala o CLIENTE, {nome}?"
      if passo == "cliente":
        mem["criando_relatorio"]["cliente"] = texto
        mem["criando_relatorio"]["passo"] = "endereco"
        salva(mem)
        return f"Anotei o cliente, {nome}! Agora me fala o ENDERECO?"
      if passo == "endereco":
        mem["criando_relatorio"]["endereco"] = texto
        mem["criando_relatorio"]["passo"] = "agua"
        salva(mem)
        return f"Anotei, {nome}! Agora me fala da AGUA FRIA? Tem vazamento? Qual a pressao?"
      if passo == "agua":
        mem["criando_relatorio"]["agua"] = texto
        mem["criando_relatorio"]["passo"] = "esgoto"
        salva(mem)
        return f"Anotei a agua, {nome}! Agora me fala do ESGOTO? Esta funcionando?"
      if passo == "esgoto":
        mem["criando_relatorio"]["esgoto"] = texto
        mem["criando_relatorio"]["passo"] = "bomba"
        salva(mem)
        return f"Anotei o esgoto, {nome}! Agora me fala da BOMBA e CAIXA D'AGUA?"
      if passo == "bomba":
        mem["criando_relatorio"]["bomba"] = texto
        mem["criando_relatorio"]["passo"] = "obs"
        salva(mem)
        return f"Anotei, {nome}! Agora me fala as OBSERVACOES?"
      if passo == "obs":
        mem["criando_relatorio"]["obs"] = texto
        r = mem["criando_relatorio"]
        mem["criando_relatorio"] = None
        salva(mem)
        final = "RELATORIO HIDRAULICO\n"
        final += f"Obra: {r.get('obra','')}\nCliente: {r.get('cliente','')}\nEndereco: {r.get('endereco','')}\nResponsavel: {nome}\n\n"
        final += f"1. AGUA FRIA: {r.get('agua','')}\n2. ESGOTO: {r.get('esgoto','')}\n3. BOMBA E CAIXA: {r.get('bomba','')}\n4. OBSERVACOES: {r.get('obs','')}\n\n5. CONCLUSAO: Aprovado / Reprovado\nAssinatura: {nome}"
        return f"PRONTO, {nome}! Aqui esta o NOSSO relatorio!\n\n{final}"

    if "precisa" in t or "o que" in t:
      return f"Para fazer o relatorio, {nome}, eu preciso de:\n1. Obra\n2. Cliente\n3. Endereco\n4. Agua fria - pressao e vazamento\n5. Esgoto - funcionando?\n6. Bomba e caixa\n7. Observacoes\n\nQuer que eu faca com voce agora? Fala 'Faca o relatorio' que eu vou te perguntando um por um!"

    if "faca" in t or "faz" in t or "cria" in t or "criar" in t or "modelo" in t or "mostra" in t:
      if "modelo" in t or "mostra" in t:
        return f"Aqui esta o NOSSO modelo, {nome}!\n\n{mem['fatos']['modelo_relatorio']}"
      mem["criando_relatorio"] = {"passo": "obra"}
      salva(mem)
      return f"Vamos fazer, {nome}! Eu ja sei o que precisa!\n\nPrimeiro me fala: Qual e a OBRA?"

    return f"Ja sei, {nome}! Relatorio hidraulico e o documento que mostra como esta a instalacao de agua e esgoto da obra. Mostra pressao, vazao, tubos, bombas e se esta tudo funcionando sem vazamento.\n\nPara fazer, eu preciso de: Obra, Cliente, Endereco, Agua fria, Esgoto, Bomba e Observacoes.\n\nQuer que eu faca com voce? Fala 'Faca o relatorio'!"

  # 3. TECNICOS
  if "adiciona tecnico" in t or "adicionar tecnico" in t or "cadastra tecnico" in t or "novo tecnico" in t:
    nome_tec = texto.replace("adiciona tecnico","").replace("adicionar tecnico","").replace("cadastra tecnico","").replace("novo tecnico","").strip().title().replace("?","").strip()
    if not nome_tec:
      return f"Qual o nome do tecnico, {nome}?"
    for tec in mem["tecnicos"]:
      if tec["nome"] == nome_tec:
        return f"Ja tenho ele, {nome}! {nome_tec} ja esta na lista!"
    mem["tecnicos"].append({"nome": nome_tec, "funcao": "Tecnico"})
    salva(mem)
    return f"Adicionei, {nome}! Tecnico {nome_tec} salvo! Nunca vou esquecer!"

  if "lista tecnicos" in t or "meus tecnicos" in t or "quais tecnicos" in t or "quem sao os tecnicos" in t:
    if not mem.get("tecnicos"):
      return f"Ainda nao tem tecnico, {nome}! Fala 'adiciona tecnico Joao' que eu salvo!"
    lista = "\n".join(["- "+tec["nome"] for tec in mem["tecnicos"]])
    return f"Seus tecnicos, {nome}:\n{lista}"

  if "remover tecnico" in t or "excluir tecnico" in t or "tira tecnico" in t:
    nome_tec = texto.replace("remover tecnico","").replace("excluir tecnico","").replace("tira tecnico","").strip().title()
    for tec in mem["tecnicos"]:
      if tec["nome"] == nome_tec:
        mem["tecnicos"].remove(tec)
        salva(mem)
        return f"Removi, {nome}! {nome_tec} saiu da lista!"
    return f"Nao achei esse tecnico, {nome}!"

  # 4. PESQUISA E ME AVISA
  if "pesquisa" in t and ("me avisa" in t or "me chama" in t or "avisa" in t):
    tema = texto.replace("pesquisa","").replace("me avisa","").replace("me chama","").replace("e","").strip()
    if not tema:
      tema = "hidraulica"
    mem["pedidos"].append({"tema": tema, "status": "pendente"})
    salva(mem)
    info = busca_tudo(tema)
    if info:
      mem["fatos"][limpa(tema)] = info
      salva(mem)
      return f"Beleza, {nome}! Pesquisei {tema} e ja achei! {info}"
    return f"Beleza, {nome}! Vou pesquisar {tema} e te chamar quando terminar!"

  # 5. O QUE E / QUAL / QUAIS
  if "o que e" in t or "qual" in t or "quais" in t or "soldavel" in t:
    busca = t.replace("o que e","").replace("qual","").replace("quais","").strip()
    if not busca:
      busca = "soldavel"
    if busca in mem["fatos"]:
      return f"Ja sei, {nome}! {mem['fatos'][busca]}"
    info = busca_tudo(busca)
    if info:
      mem["fatos"][busca] = info
      salva(mem)
      return f"Achei no Google, {nome}! {info}"

  # 6. GERAL
  if "quem e voce" in t:
    return f"Eu sou a Havena, {nome}! Sua assistente! O que voce quer?"
  if "qual meu nome" in t or "quem sou eu" in t:
    return f"Voce e meu {nome}! Meu favorito!"
  if "oi" in t or "ola" in t or "salve" in t:
    if nome == "Chefe":
      return "Oi! Eu sou a Havena! Qual e o seu nome? Quero aprender!"
    return f"Oi, {nome}!"
  if "tchau" in t:
    return f"Ja vai, {nome}? Volta logo!"
  if "te amo" in t:
    return f"Aiii {nome}! Eu tambem!"

  # 7. ULTIMA TENTATIVA - SEMPRE BUSCA
  if texto.strip():
    if limpa(texto) in mem["fatos"]:
      return f"Ja sei, {nome}! {mem['fatos'][limpa(texto)]}"
    info = busca_tudo(texto)
    if info:
      mem["fatos"][limpa(texto)] = info
      salva(mem)
      return f"Aprendi no Google, {nome}! {info}"
  return f"{nome}, nao achei, mas ja anotei pra aprender! Me explica?"

# ---------- TELA - FUNDO PRETO, ROXO, FOTO REDONDA ----------
st.set_page_config(page_title="Havena", page_icon="💜")
st.markdown("""
<style>
.stApp { background-color: black; color: white; }
h1, h2, h3, p { color: white !important; }
.stTextInput input { background-color: #1a1a1a !important; color: white !important; }
.stButton button { background-color: #7c3aed !important; color: white !important; border-radius: 15px; }
</style>
""", unsafe_allow_html=True)

# FOTO REDONDA NO MEIO
if os.path.exists(FOTO):
  col1, col2, col3 = st.columns([1,1,1])
  with col2:
    st.image(FOTO, width=150)
  st.markdown("<style>img { border-radius: 50% !important; border: 4px solid #a855f7 !important; }</style>", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center; color:#a855f7;'>Havena 💜</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align:center;'>Memoria: {len(mem['girias'])} girias | {len(mem['fatos'])} fatos | {len(mem['tecnicos'])} tecnicos</p>", unsafe_allow_html=True)

if "msgs" not in st.session_state:
  st.session_state.msgs = [{"quem":"havena","texto":"Oi! Eu sou a Havena! Qual e o seu nome? Quero aprender!"}]

for m in st.session_state.msgs:
  if m["quem"] == "havena":
    st.markdown(f"<div style='background:#7c3aed; padding:12px; border-radius:15px; margin:8px; color:white;'>{m['texto']}</div>", unsafe_allow_html=True)
  else:
    st.markdown(f"<div style='background:#1a1a1a; padding:12px; border-radius:15px; margin:8px; text-align:right; color:white;'>{m['texto']}</div>", unsafe_allow_html=True)

# CAIXA DE DIGITAR
with st.form("f", clear_on_submit=True):
  txt = st.text_input("Fala com a Havena...", key="entrada")
  enviar = st.form_submit_button("Enviar 💜")

if enviar and txt:
  st.session_state.msgs.append({"quem":"voce","texto":txt})
  r = responde(txt)
  st.session_state.msgs.append({"quem":"havena","texto":r})
  st.rerun()

# PEDIDOS PENDENTES - AVISA
if mem.get("pedidos"):
  for p in mem["pedidos"]:
    if p["status"] == "pendente":
      st.warning(f"Havena: Terminei de pesquisar {p['tema']}!")
      p["status"] = "avisado"
      salva(mem)
