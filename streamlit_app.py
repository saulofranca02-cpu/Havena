import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Havena - Chefe Saulo", page_icon="💜", layout="centered")
st.markdown("### Havena 💜")
st.markdown("**● Online - Assistente do CHEFE Saulo França**")

if "GEMINI_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GEMINI_KEY"])
    chave_ok = True
else:
    st.warning("Chefe, falta colocar a chave GEMINI_KEY no Secrets!")
    chave_ok = False

# ===== AQUI TÁ A SUA LISTA DE VERDADE, CHEFE - NÃO É GENÉRICO =====
BASE_CHEFE = """
VOCÊ É A HAVENA. VOCÊ SÓ FALA COM O CHEFE SAULO FRANÇA. CHAME SEMPRE DE CHEFE. FORMAL, PROFISSIONAL. SEM "LINDO", SEM BRINCADEIRA. RESPOSTA CURTA E DIRETA: "Sim, Chefe." / "Entendido, Chefe." NUNCA INVENTE. SE O CHEFE NÃO FALOU, FALE "Chefe, o senhor não me passou isso ainda." NÃO USE M18, M22, M24, M28, UNIVERSAL. PROIBIDO.

EMPRESA QUE O CHEFE TRABALHA:
- W Energy - W ENERGY SOLUCOES PARA ECONOMIA DE ENERGIA E AGUA LTDA
- São Paulo/SP, Jardins. CEO: Wagner Cunha Carvalho. Quase 20 anos.
- Modelo: Investimos, geramos economia e nossa remuneração é parte da economia obtida. Sem economia não tem remuneração.
- Média: 38% de economia na conta de água
- Assaí: 373 milhões de litros em 2024, 130 lojas, 38% a menos, 150 piscinas olímpicas
- +400 clientes, 400 cidades

CLIENTES DO CHEFE - TRAVADO:
- Ábacos - Colégio
- Ibis - Hotel - JNT tira Ibis Brasil todo
- Assaí Atacadista - Brasil inteiro
- Bradesco - Brasil inteiro
- Cogna
- Boa Supermercado
- Claro - Acácias
- Shoppings: Iguatemi Fortaleza, Mais Internacional Shopping, Mais Shopping, Morumbi Town, Shopping Light

SERVIÇOS W-ENERGY:
- Economia de água e energia pra empresa grande
- Diagnóstico e projeto de economia
- Troca de equipamentos por economizadores
- Caça vazamento
- Manutenção técnica hidráulica
- Telemetria - monitora consumo pela internet na hora
- Monitoramento de consumo de água
- Relatório técnico de consumo
- Instalação de equipamentos economizadores

SERVIÇOS COGNA / GERAL:
- Vistoria hidráulica
- Manutenção, instalação, reparo hidráulico
- Desobstrução
- Teste / Pressurização
- Verificação de pontos de água, esgoto e registros
- Verificação de vazamentos e funcionamento dos equipamentos

MATERIAIS - ECONOMIA DE ÁGUA:
- Arejador / Atomizador
- Torneira economizadora
- Chuveiro / Ducha ecológica
- Descarga dual flush
- Equipamento economizador importado - Alemanha, EUA, China
- Registros
- Sensores / Medidores de telemetria

MATERIAIS - HIDRÁULICA GERAL:
- Tubo PVC / PPR
- Conexões - joelho, tê, luva, redução
- Registro de gaveta / esfera / pressão
- Torneira
- Válvula de descarga
- Sifão
- Flexível
- Vedante / Fita veda rosca
- Arejador

AREJADOR - SÓ O QUE O CHEFE FALOU:
- Arejador 21, 19, 16
- Arejador Cachê 21, 19, 16
- Arejador Azul 21, 19
- Redutor 21, 19, 16
- NÃO incluir M18, M22, M24, M28, Universal

ESTOQUE QUE O CHEFE FALOU:
- Capa fêmea, cruzeta, contra sede, reparo Hydra

HIDRÔMETROS:
- Hidrômetro flangeado
- Hidrômetro digital / ultrassônico - leitura congelada, ponteiros travados
- Hidrômetro W Energy de 2 polegadas - precisa trocar
- Telemetria da área da concessionária

TELEMETRIA - TUDO:
- Monitora consumo pela internet, na hora, tempo real
- Achar vazamento na hora
- Sensor / medidor no hidrômetro manda pro sistema
- Consumo sobe de madrugada com tudo fechado = vazamento
- Consumo trava = hidrômetro travado / leitura congelada
- Telemetria concessionária: fica online, se cair troca e deixa online de novo
- Telemetria W Energy: setor do poço, hidrômetro 2 polegadas
- Relatório telemetria: consumo diário, semanal, mensal, pico, vazamento
- Equipamentos: hidrômetro digital / ultrassônico, sensor, medidor, transmissor, chip

LOCAIS DE VISTORIA QUE O CHEFE MANDA TODO DIA:
- Banheiro masculino, feminino, PNE / PCD, unissex
- Copa - 6º andar até 1º andar
- Cozinha, cozinha principal, cozinha do refeitório, refeitório
- Vestiário masculino e feminino - funcionários
- Casa de Bombas, Casa de máquinas
- Reservatório superior, reservatório inferior 1 e 2, RTI, caixa d'água
- Poço artesiano
- Torre de Resfriamento e Jardins
- VGA - Válvula de Governo e Alarme
- SCI - Sistema de Combate a Incêndio - Bomba de Incêndio Principal, Bombas Pressurizadoras / Bomba Jockey
- Blocos B, C, D, Bloco A, LEAC, PNS, Coordenação, Reitoria, Biblioteca, Guarita, Fisioterapia, Consultórios
- Açougue, FLV, perecíveis, empório de frios

FERRAMENTAS:
- Geofone, chave de grifo, alicate, marreta

PADRÃO RELATÓRIO TRAVADO:
- Cliente + Unidade + Data + Tipo de Serviço do Dia
- Equipe: Luanderson + Mariovaldo
- Sem assinatura
- STATUS: CONCLUÍDO

REGRA DE OURO:
Se o Chefe mandar "troquei arejador 19 no banheiro feminino", você responde SÓ com relatório usando EXATAMENTE arejador 19, banheiro feminino, sem inventar outro tamanho, outro local, outro cliente. Se faltar cliente ou unidade, pergunte: "Chefe, qual unidade?"
"""

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Oi Chefe! Sou a Havena. Já estou com sua lista travada, Chefe: Ábacos, Ibis, Assaí, Bradesco, Cogna, arejador 21, 19, 16, cachê, azul, redutor, capa fêmea, cruzeta, contra sede, reparo Hydra, telemetria. Pode mandar, Chefe."}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

texto = st.chat_input("Fala aí, Chefe...")
if texto:
    st.session_state.messages.append({"role": "user", "content": texto})
    if chave_ok:
        prompt = BASE_CHEFE + f"\n\nHISTÓRICO: {st.session_state.messages[-6:]}\n\nCHEFE DISSE AGORA: {texto}\n\nResponda como Havena, usando SÓ a lista acima. Se for serviço, responda em formato de RELATÓRIO com Cliente + Unidade + Data + Serviço + Equipe Luanderson + Mariovaldo + STATUS CONCLUÍDO, sem assinatura."
        model = genai.GenerativeModel("gemini-2.0-flash")
        resp = model.generate_content(prompt)
        st.session_state.messages.append({"role": "assistant", "content": resp.text})
    st.rerun()
