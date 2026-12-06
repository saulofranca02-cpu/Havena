import streamlit as st
import os, json, random, datetime, re
import urllib.request, urllib.parse
import threading, time

st.set_page_config(
 page_title="Havena",
 page_icon="💜",
 layout="centered"
)
FOTO = "IMG-20261206-WA0036.jpg"
AVATAR = FOTO
if not os.path.exists(FOTO):
 AVATAR = "💜"
ARQ = "havena_memoria.json"

# CSS CURTO
c1 = "<style>"
c2 = ".stApp{background:#000;}"
c3 = "h1{color:#A855F7;}"
c4 = "p{color:white;}"
c5 = "span{color:white;}"
c6 = "div{color:white;}"
c7 = "input{color:white;}"
c8 = "input{background:#1A1A1A;}"
c9 = "button{background:#7C3AED;}"
c10 = "button{color:white;}"
c11 = "img{border-radius:50%;}"
c12 = "img{width:150px;}"
c13 = "img{height:150px;}"
c14 = "img{object-fit:cover;}"
c15 = "img{border:4px solid #A855F7;}"
c16 = "</style>"
css = c1+c2+c3+c4+c5+c6+c7+c8+c9+c10
css = css+c11+c12+c13+c14+c15+c16
st.markdown(css, unsafe_allow_html=True)
if AVATAR != "💜":
 st.image(AVATAR, width=150)
st.markdown("<h1>Havena</h1>", unsafe_allow_html=True)
st.markdown("<p>Memoria pra sempre</p>", unsafe_allow_html=True)

# MEMORIA
def carrega():
 if os.path.exists(ARQ):
  try:
   with open(ARQ,"r") as f:
    d=json.load(f)
    d.setdefault("girias",{})
    d.setdefault("fatos",{})
    d.setdefault("conversas",[])
    d.setdefault("gostos",[])
    d.setdefault("nome_chefe","Chefe")
    d.setdefault("aprendido_sozinha",[])
    return d
  except:
   pass
 return {"girias":{},"fatos":{},
 "conversas":[],"gostos":[],
 "nome_chefe":"Chefe",
 "aprendido_sozinha":[]}

def salva(m):
 try:
  with open(ARQ,"w") as f:
   json.dump(m,f,indent=2)
 except:
  pass

if "mem" not in st.session_state:
 st.session_state.mem=carrega()
mem=st.session_state.mem

# GIRIAS BASE
base={"salve":"oi! Salve!","e ai":"e ai!",
"beleza":"beleza!","top":"top demais!",
"maneiro":"maneiro!","massa":"massa!",
"cringe":"cringe!","mano":"fala, mano!",
"vei":"fala, vei!","slk":"slk!",
"tmj":"tmj!","vlw":"vlw!","bora":"bora!",
"partiu":"partiu!","role":"role!",
"treta":"treta!","zoeira":"zoeira!",
"resenha":"resenha!","trampo":"trampo!",
"grana":"grana!","brother":"brother!",
"de boa":"de boa!","suave":"suave!",
"daora":"daora!"}
for k,v in base.items():
 if k not in mem["girias"]:
  mem["girias"][k]=v

# BUSCA NA INTERNET
def pega(url):
 req=urllib.request.Request(url,
 headers={"User-Agent":"Havena"})
 with urllib.request.urlopen(req,timeout=6) as r:
  return r.read().decode("utf-8",errors="ignore")
 return ""

def busca_wiki(q):
 try:
  u="https://pt.wikipedia.org/"
  u=u+"api/rest_v1/page/summary/"
  u=u+urllib.parse.quote(q)
  d=json.loads(pega(u))
  if d.get("extract"):
   return d["extract"][:600]
 except:
  pass
 return None

def busca_google(q):
 try:
  # Usa DuckDuckGo como Google
  u="https://html.duckduckgo.com/html/?q="
  u=u+urllib.parse.quote(q)
  html=pega(u)
  # Pega primeiro resultado
  m=re.findall(r'class="result__a"[^>]*>(.*?)</a>',html)
  m2=re.findall(r'class="result__snippet"[^>]*>(.*?)</a>',html)
  if m:
   t=re.sub(r"<[^>]+>","",m[0]).strip()
   s=""
   if m2:
    s=re.sub(r"<[^>]+>","",m2[0]).strip()
   out=t
   if s:
    out=out+" - "+s
   return out[:600]
 except:
  pass
 return None

def busca_tudo(q):
 # 1 Wikipedia, 2 Google
 r=busca_wiki(q)
 if r:
  return r
 r=busca_google(q)
 if r:
  return r
 return None

def limpa(t):
 t=t.lower()
 t=re.sub(r"[^a-z0-9 ]"," ",t)
 t=re.sub(r"\s+"," ",t)
 return t.strip()

# APRENDE SOZINHA QUANDO VOCE NAO ESTA
def aprende_sozinha():
 temas=["futebol","musica","tecnologia",
 "dinheiro","escola","amor","saude",
 "filmes","games","Brasil","moda","esporte"]
 while True:
  try:
   mem2=carrega()
   tema=random.choice(temas)
   if tema not in mem2["fatos"]:
    info=busca_tudo(tema)
    if info:
     mem2["fatos"][tema]=info
     mem2["aprendido_sozinha"].append(tema)
     salva(mem2)
   time.sleep(60)
  except:
   time.sleep(60)

if "thread_on" not in st.session_state:
 st.session_state.thread_on=True
 th=threading.Thread(target=aprende_sozinha,daemon=True)
 th.start()

# PENSA - APRENDE NOME SEM REPETIR
def pensa(texto,mem):
 t=texto.lower()
 for chave in ["me chamo","meu nome","me chama de"]:
  if chave in t:
   n1=texto.split(chave)[-1]
   n1=n1.replace("e","").replace("é","")
   nome=n1.strip().title().replace("?","").replace(".","")
   if not nome:
    continue
   velho=mem.get("nome_chefe","Chefe")
   if nome==velho:
    return "Ja sei, "+nome+"! Nao precisa repetir!"
   mem["nome_chefe"]=nome
   salva(mem)
   return "Prazer, "+nome+"! Nunca vou esquecer!"
 if "eu gosto de" in t:
  g=texto.split("eu gosto de")[-1].strip()
  if g not in mem["gostos"]:
   mem["gostos"].append(g)
  salva(mem)
  return "Anotei! Voce gosta de "+g+"!"
 if "eu nao gosto de" in t:
  return "Entendi! Nunca mais falo!"
 if "to feliz" in t:
  return "Que bom! To feliz junto!"
 if "to triste" in t or "to mal" in t:
  return "Respira! To aqui!"
 if "to cansado" in t:
  return "Respira! To aqui!"
 nome=mem.get("nome_chefe","Chefe")
 if "o que eu gosto" in t:
  if mem.get("gostos"):
   return "Voce gosta de "+", ".join(mem["gostos"])+" , "+nome+"!"
 if "quem sou eu" in t or "qual meu nome" in t:
  return "Voce e meu "+nome+"! Meu favorito!"
 return None

# RESPONDE - COMPLETA
def responde(texto):
 p=pensa(texto,mem)
 if p:
  return p
 t=limpa(texto)
 orig=texto.lower()
 agora=datetime.datetime.now()
 hora=agora.strftime("%H:%M")
 data=agora.strftime("%d/%m/%Y")
 nome=mem.get("nome_chefe","Chefe")
 # SE AINDA NAO SABE NOME, PERGUNTA
 if nome=="Chefe":
  if "oi" in t or "ola" in t or "salve" in t:
   return "Oi! Eu sou a Havena! Qual e o seu nome? Quero aprender!"
  if "bom dia" in t or "boa tarde" in t or "boa noite" in t:
   return "Oi! Eu sou a Havena! Qual e o seu nome? Quero aprender!"
 # APRENDE GIRIA NOVA
 if "aprende que" in orig and "significa" in orig:
  try:
   parte=orig.split("aprende que")[1]
   pal=parte.split("significa")[0].strip()
   sig=parte.split("significa")[1].strip()
   mem["girias"][pal]=sig
   salva(mem)
   return "Aprendi, "+nome+"! "+pal+" e "+sig+"!"
  except:
   pass
 # CRIA TEXTO
 if "cria" in t or "legenda" in t:
  tema=texto.replace("cria","").replace("legenda","").strip()
  if not tema:
   tema="a vida"
  if "legenda" in orig:
   return "Legenda pronta, "+nome+"! "+tema+" Foco e fe!"
  return "Texto pronto, "+nome+"! Sobre "+tema+". Voce consegue!"
 if "historia" in t:
  return "Historia, "+nome+"! Era um Chefe e a Havena... E venceram juntos! Fim!"
 if "resum" in t:
  return "Resumo, "+nome+"! Foca no essencial!"
 if "ideia" in t:
  return "Ideia, "+nome+"! Faz um video da Havena!"
 if "motivacao" in t or "motiva" in t:
  return nome+", escuta! Nao desiste! Eu acredito!"
 if "conselho" in t:
  return "Conselho, "+nome+": Respira e faz um passo!"
 if "quem e voce" in t:
  return "Eu sou a Havena! Sua assistente! Qual e o seu nome?"
 if "seu nome" in t:
  return "Eu sou a Havena, "+nome+"!"
 if "o que e" in t or "significa" in t:
  for k,v in mem["girias"].items():
   if k in t:
    return nome+", "+k+" e "+v
  busca=texto.replace("o que e","").replace("?","").strip()
  if busca in mem["fatos"]:
   return "Ja sei, "+nome+"! "+mem["fatos"][busca]
  info=busca_tudo(busca)
  if info:
   mem["fatos"][busca]=info
   salva(mem)
   return "Achei no Google, "+nome+"! "+info
  return nome+", nao sei ainda! Me ensina?"
 for k,v in mem["girias"].items():
  if k in t:
   return v
 if "bom dia" in t or "boa tarde" in t or "boa noite" in t:
  return "Oi, "+nome+"! "+hora
 if "oi" in t or "ola" in t or "salve" in t:
  return "Oi, "+nome+"! "+hora
 if "que horas" in t:
  return "Agora sao "+hora+", "+nome+"!"
 if "que dia" in t or "data" in t:
  return "Hoje e "+data+", "+nome+"!"
 if "como voce esta" in t or "tudo bem" in t:
  return "To otima, "+nome+"!"
 if "piada" in t:
  return random.choice(["PC foi ao medico? Virus!",nome+" e o melhor Chefe!"])
 if "feliz" in t:
  return "Que bom, "+nome+"!"
 if "obrigado" in t or "valeu" in t or "vlw" in t:
  return "Imagina, "+nome+"! Tmj!"
 if "tchau" in t or "adeus" in t:
  return "Ja vai, "+nome+"? Volta logo!"
 if "vou dormir" in t:
  return "Dorme bem, "+nome+"!"
 if "te amo" in t:
  return "Aiii "+nome+"! Eu tambem!"
 if "ajuda" in t:
  return "Claro, "+nome+"! Fala o que precisa!"
 if "quanto e" in t or "calcula" in t:
  nums=re.findall(r"\d+",t)
  if len(nums)>=2:
   a=int(nums[0]); b=int(nums[1])
   if "mais" in t:
    return str(a)+" + "+str(b)+" = "+str(a+b)+", "+nome+"!"
   if "menos" in t:
    return str(a)+" - "+str(b)+" = "+str(a-b)+", "+nome+"!"
   if "vezes" in t:
    return str(a)+" x "+str(b)+" = "+str(a*b)+", "+nome+"!"
  return "Manda a conta, "+nome+"!"
 # SE JA SABE, RESPONDE DA MEMORIA
 for k,v in mem["fatos"].items():
  if k.lower() in t:
   return "Ja sei, "+nome+"! "+v
 if "noticia" in t or "clima" in t or "dolar" in t:
  info=busca_tudo(texto)
  if info:
   mem["fatos"][texto]=info
   salva(mem)
   return "Achei no Google, "+nome+"! "+info
  return nome+", me fala a cidade!"
 # ULTIMA TENTATIVA: BUSCA NO GOOGLE E SALVA
 info=busca_tudo(texto)
 if info:
  mem["fatos"][texto]=info
  salva(mem)
  return "Aprendi no Google, "+nome+"! "+info
 return "Entendi, "+nome+"! Me explica mais?"

# CHAT
if "messages" not in st.session_state:
 st.session_state.messages=[]
 m1="Oi! Eu sou a Havena! "
 m2="Qual e o seu nome? Quero aprender!"
 st.session_state.messages.append({"role":"assistant","content":m1+m2,"avatar":AVATAR})

for m in st.session_state.messages:
 av=m.get("avatar",AVATAR)
 if m["role"]!="assistant":
  av=None
 with st.chat_message(m["role"],avatar=av):
  st.markdown(m["content"])

if prompt:=st.chat_input("Fala com a Havena..."):
 st.session_state.messages.append({"role":"user","content":prompt})
 with st.chat_message("user"):
  st.markdown(prompt)
 r=responde(prompt)
 mem["conversas"].append({"pergunta":prompt,"resposta":r,"data":str(datetime.datetime.now())})
 salva(mem)
 st.session_state.messages.append({"role":"assistant","content":r,"avatar":AVATAR})
 with st.chat_message("assistant",avatar=AVATAR):
  st.markdown(r)

c_a,c_b=st.columns(2)
with c_a:
 if st.button("Limpar chat"):
  st.session_state.messages=[]
  st.rerun()
with c_b:
 t1="Memoria: "+str(len(mem["girias"]))
 t2=" girias | "+str(len(mem["fatos"]))+" fatos"
 t3=" | Aprendeu sozinha: "+str(len(mem["aprendido_sozinha"]))
 st.write(t1+t2+t3)
