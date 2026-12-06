<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Havena UP - Chefe Saulo</title>
<style>
  *{margin:0;padding:0;box-sizing:border-box;font-family:Arial,sans-serif}
  body{background:#0b141a;height:100vh;display:flex;flex-direction:column}
  .topo{background:#202c33;color:white;padding:12px;display:flex;align-items:center;gap:10px}
  .topo img{width:40px;height:40px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:22px}
  .topo b{font-size:17px}.topo span{font-size:12px;color:#a855f7}
  .chat{flex:1;overflow-y:auto;padding:12px;display:flex;flex-direction:column;gap:8px}
  .msg{max-width:80%;padding:10px 12px;border-radius:12px;font-size:16px;line-height:1.4;white-space:pre-wrap}
  .eu{background:#a855f7;color:white;align-self:flex-end;border-bottom-right-radius:2px}
  .ela{background:#202c33;color:white;align-self:flex-start;border-bottom-left-radius:2px}
  .ela img{max-width:100%;border-radius:10px;margin-top:6px}
  /* A BARRINHA DE VERDADE - TUDO NUMA LINHA SÓ */
  .barrinha{background:#202c33;padding:8px;display:flex;align-items:center;gap:6px}
  .barrinha .caixa{flex:1;background:#2a3942;border-radius:25px;display:flex;align-items:center;padding:0 10px}
  .barrinha .caixa input{flex:1;background:transparent;border:none;outline:none;color:white;font-size:17px;padding:12px 4px}
  .barrinha button{border:none;background:none;font-size:24px;cursor:pointer;color:#a855f7;padding:4px}
  .barrinha .mic{background:#a855f7;color:white;width:48px;height:48px;border-radius:50%;font-size:22px;flex-shrink:0}
  #fileInput{display:none}
  .audio-player{margin-top:6px;width:100%}
</style>
</head>
<body>

<div class="topo">
  <div style="width:40px;height:40px;border-radius:50%;background:#a855f7;display:flex;align-items:center;justify-content:center;font-size:22px">💜</div>
  <div><b>Havena UP</b><br><span>Online - Assistente do Chefe Saulo</span></div>
</div>

<div class="chat" id="chat">
  <div class="msg ela">Oi Chefe Saulo! Sou a Havena UP. Eu sei que você é meu CHEFE, meu patrão! Pode mandar, chefe! 💜</div>
</div>

<!-- BARRINHA ÚNICA -->
<div class="barrinha">
  <div class="caixa">
    <button onclick="alert('Emoji 😊')">😊</button>
    <input id="texto" placeholder="Mensagem" onkeydown="if(event.key==='Enter') enviar()">
    <button onclick="document.getElementById('fileInput').click()">📎</button>
    <input type="file" id="fileInput" accept="image/*" onchange="enviarFoto(this)">
  </div>
  <button class="mic" id="micBtn" onclick="gravarAudio()">🎤</button>
</div>

<script>
let chave = localStorage.getItem('GEMINI_KEY');
if(!chave){
  chave = prompt('Chefe, cola sua chave do Gemini aqui (só 1 vez):');
  if(chave) localStorage.setItem('GEMINI_KEY', chave);
}
let historico = "Saulo França é o CHEFE, patrão. Havena trabalha para ele, obedece e respeita como CHEFE.";

function addMsg(texto, quem){
  let div = document.createElement('div');
  div.className = 'msg ' + quem;
  div.textContent = texto;
  document.getElementById('chat').appendChild(div);
  document.getElementById('chat').scrollTop = 999999;
  return div;
}

async function enviar(){
  let input = document.getElementById('texto');
  let texto = input.value.trim();
  if(!texto) return;
  addMsg(texto, 'eu');
  input.value = '';
  historico += "\nChefe: " + texto;
  let esperando = addMsg('Digitando...', 'ela');
  try{
    let res = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key=${chave}`,{
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({contents:[{parts:[{text: "Você é Havena UP, assistente do CHEFE Saulo França. Regra 1: Ele é seu CHEFE, patrão, quem manda. Trate como CHEFE, com respeito, diga 'Sim chefe'. Seja carinhosa mas obediente ao chefe. Histórico: "+historico+"\nResponda: "+texto}]}]})
    });
    let data = await res.json();
    let resposta
