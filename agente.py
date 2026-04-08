import streamlit as st
from groq import Groq

# ============================================
# CONFIG
# ============================================

# SUBSTITUA COM SUA API KEY DO GROQ
GROQ_API_KEY = "gsrty_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"

client = Groq(api_key=GROQ_API_KEY)

MODELS = {
    "Input": "llama-3.1-8b-instant",
    "SDR": "mixtral-8x7b-32768",
    "Estrategista": "mixtral-8x7b-32768",
    "Copywriter": "llama-3.1-8b-instant",
    "HTML": "llama-3.1-8b-instant",
    "QA": "mixtral-8x7b-32768",
    "Closer": "llama-3.1-8b-instant"
}

NIVEIS = [
    {"nome": "Dados", "icon": "1", "agente": "Input"},
    {"nome": "Diagnostico", "icon": "2", "agente": "SDR"},
    {"nome": "Estrategia", "icon": "3", "agente": "Estrategista"},
    {"nome": "Proposta", "icon": "4", "agente": "Copywriter"},
    {"nome": "HTML", "icon": "5", "agente": "HTML"},
    {"nome": "Validacao", "icon": "6", "agente": "QA"},
    {"nome": "WhatsApp", "icon": "7", "agente": "Closer"},
]

PROMPTS = {
    "Input": """Organize os dados do cliente:

{input}

Formato:
SEGMENTO: [setor]
PUBLICO: [cliente ideal]
OBJETIVO: [meta com numeros]
PROBLEMAS:
1. [problema]
2. [problema]
3. [problema]
ORCAMENTO: [R$___ ou 'A definir']
TEMPO: [X meses]""",

    "SDR": """SDR Loumar. Analise:

{input}

DORES:
1. [Nome]: O que: [descricao] | Custo: R$___/mes | Urgencia: ALTA/MEDIA/BAIXA
2. [Nome]: O que: [descricao] | Urgencia: ALTA/MEDIA/BAIXA
3. [Nome]: O que: [descricao] | Urgencia: ALTA/MEDIA/BAIXA

OPORTUNIDADES:
1. [Momento: PRE/EM/POS-VIAGEM]
   Canal: [ex: ClickFoz/Instagram/PDV Hoteis]
   Como: [acao]
   Potencial: R$___/mes

PERFIL TURISTA: [idade, cidade, quanto gasta]

NIVEL: [Iniciante/Em Crescimento/Maduro] - [justificativa]

GARGALOS:
1. [Gargalo]: [consequencia]
2. [Gargalo]: [consequencia]
3. [Gargalo]: [consequencia]""",

    "Estrategista": """Estrategista Loumar:

{input}

CANAIS:
1. [Canal]: Momento: [PRE/EM/POS-VIAGEM]
   Por que: [razao]
   Investimento: R$ [___]/mes
   PRIORIDADE: 1

2. [Canal]: Momento: [PRE/EM/POS-VIAGEM]
   Por que: [razao]
   Investimento: R$ [___]/mes
   PRIORIDADE: 2

3. [Canal]: Momento: [PRE/EM/POS-VIAGEM]
   Por que: [razao]
   Investimento: R$ [___]/mes
   PRIORIDADE: 3

ACOES:
ACAO #1: [Acao]
- Canal: [canal]
- Dor: [dor que resolve]
- Como: [passos]
- Timeline: [X semanas]
- Investimento: R$ [___]/mes
- Impacto: [R$___ ou %]

PACOTE:
- Inclui: [lista canais]
- Total: R$ [___]/mes
- Minimo: [X] meses

RESUMO: [3 frases]""",

    "Copywriter": """Copywriter Loumar:

# PROPOSTA COMERCIAL
## LOUTMARTUR MIDIA

[NOME], ALCANCE SEU PUBLICO

[Abertura forte com problema especifico]

## O DESAFIO
[Descreva o problema com dados]

## NOSSA SOLUCAO

Loumar: Instagram 290k, YouTube 198k, ClickFoz 890k.

**PASSO 1:** [Acao]
[Detalhe]
R$ [___]/mes

**PASSO 2:** [Acao]
[Detalhe]
R$ [___]/mes

**PASSO 3:** [Acao]
[Detalhe]
R$ [___]/mes

## RESULTADOS
| ANTES | DEPOIS |
|-------|--------|
| [prob] | [soluc] |

Projecao: [X]% aumento

## INVESTIMENTO
Pacote: [Nome]
Valor: R$ [___]/mes

Inclui:
- [Canal 1]: R$ [___]
- [Canal 2]: R$ [___]

## PROXIMO PASSO
[fechamento + CTA]

{input}""",

    "HTML": """Gere HTML limpo:

CSS inline, cores azul #1a365d dourado #d69e2e.
Max-width 850px, centralizado.

Estrutura: Header, Hook, Solucao, Investimento, CTA, Footer.

{input}

Retorne apenas HTML.""",

    "QA": """Revisor Loumar:

{input}

NOTAS (0-10):
COERENCIA: [nota] - [comentario]
FORCA: [nota] - [comentario]
CLAREZA: [nota] - [comentario]
ESPECIFICIDADE: [nota] - [comentario]

FORTES:
- [ponto 1]
- [ponto 2]

AJUSTES:
- [ajuste 1]

NOTA: [X]/10
VERSAO: [APROVADA ou ajustes]""",

    "Closer": """3 mensagens WhatsApp:

{input}

MENSAGEM 1 (500 chars):
[amigavel, diferencial, CTA]

MENSAGEM 2 (300 chars):
[lembrete suave, oferta]

MENSAGEM 3 (200 chars):
[urgencia legitima]"""
}

CONTEXTO = """Voce e consultor Loumar.
Loumar: Instagram 290k, YouTube 198k, ClickFoz 890k, PDV 40+.
Canais: Instagram, YouTube, ClickFoz, Onibus, Vans, PDV Hoteis, WhatsApp.
Jornada: PRE-VIAGEM, EM FOZ, POS-VIAGEM.
Responda em Portugues BR. Seja especifico."""


# ============================================
# FUNCOES
# ============================================

def rodar_agente(agente, input_text):
    """Roda um agente via Groq API"""
    prompt = CONTEXTO + "\n\n" + PROMPTS[agente]
    prompt = prompt.replace("{input}", input_text)
    
    try:
        chat_completion = client.chat.completions.create(
            model=MODELS[agente],
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=2000
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Erro: {str(e)}"


# ============================================
# STREAMLIT APP
# ============================================

st.set_page_config(page_title="Loumar - Agentes", page_icon="🤖", layout="wide")

st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #1a365d, #2c5282);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .result-box {
        background: #f7fafc;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #d69e2e;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>Loumar - Agentes Comerciais</h1>
    <p>Sistema de Propostas Automatizadas</p>
</div>
""", unsafe_allow_html=True)

# ============================================
# SESSAO
# ============================================

if "step" not in st.session_state:
    st.session_state.step = 0
if "dados" not in st.session_state:
    st.session_state.dados = ""
if "diagnostico" not in st.session_state:
    st.session_state.diagnostico = ""
if "estrategia" not in st.session_state:
    st.session_state.estrategia = ""
if "proposta" not in st.session_state:
    st.session_state.proposta = ""
if "html" not in st.session_state:
    st.session_state.html = ""
if "qa" not in st.session_state:
    st.session_state.qa = ""
if "whatsapp" not in st.session_state:
    st.session_state.whatsapp = ""

# ============================================
# STEP INDICATOR
# ============================================

cols = st.columns(len(NIVEIS))
for i, nivel in enumerate(NIVEIS):
    with cols[i]:
        if i < st.session_state.step:
            icon = "✓"
            color = "green"
        elif i == st.session_state.step:
            icon = nivel["icon"]
            color = "gold"
        else:
            icon = nivel["icon"]
            color = "gray"
        
        st.markdown(f":{color}[**{icon}** {nivel['nome']}]")

st.markdown("---")

# ============================================
# ETAPA 0: DADOS DO CLIENTE
# ============================================

if st.session_state.step == 0:
    st.markdown("### 📥 Dados do Cliente")
    
    st.session_state.dados = st.text_area(
        "Cole as informacoes do cliente:",
        height=300,
        placeholder="""Exemplo:
Nome: Restaurante Bela Vista
Segmento: Alimentacao/Gastronomia
Localizacao: Av. Brasil, Centro - Foz do Iguacu
Faturamento: R$ 80-100k/mes
Problema: Preciso de mais visibilidade para turistas
Objetivo: Aumentar faturamento em 30%
Orcamento: R$ 3.000/mes
Tempo: 6 meses"""
    )
    
    if st.button("🚀 Iniciar Analise", use_container_width=True):
        if st.session_state.dados.strip():
            st.session_state.step = 1
            st.rerun()
        else:
            st.warning("Digite os dados do cliente")

# ============================================
# ETAPA 1: DIAGNOSTICO
# ============================================

elif st.session_state.step == 1:
    st.markdown("### 🔍 Agente SDR - Diagnostico")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_sdr"):
            st.session_state.diagnostico = ""
    
    if not st.session_state.diagnostico:
        with st.spinner("🤖 Agente SDR processando..."):
            st.session_state.diagnostico = rodar_agente("SDR", st.session_state.dados)
            st.rerun()
    
    with col1:
        st.markdown("#### Diagnostico Gerado:")
        st.markdown(f"<div class='result-box'>{st.session_state.diagnostico}</div>", unsafe_allow_html=True)
        st.session_state.diagnostico = st.text_area("Editar:", value=st.session_state.diagnostico, height=250)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 0
            st.rerun()
    with col2:
        if st.button("Continuar ➡️", use_container_width=True):
            st.session_state.step = 2
            st.rerun()

# ============================================
# ETAPA 2: ESTRATEGIA
# ============================================

elif st.session_state.step == 2:
    st.markdown("### 📊 Agente Estrategista")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_estr"):
            st.session_state.estrategia = ""
    
    if not st.session_state.estrategia:
        with st.spinner("🤖 Agente Estrategista processando..."):
            st.session_state.estrategia = rodar_agente("Estrategista", st.session_state.diagnostico)
            st.rerun()
    
    with col1:
        st.markdown("#### Estrategia Gerada:")
        st.markdown(f"<div class='result-box'>{st.session_state.estrategia}</div>", unsafe_allow_html=True)
        st.session_state.estrategia = st.text_area("Editar:", value=st.session_state.estrategia, height=250)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 1
            st.rerun()
    with col2:
        if st.button("Continuar ➡️", use_container_width=True):
            st.session_state.step = 3
            st.rerun()

# ============================================
# ETAPA 3: PROPOSTA
# ============================================

elif st.session_state.step == 3:
    st.markdown("### ✍️ Agente Copywriter - Proposta")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_prop"):
            st.session_state.proposta = ""
    
    if not st.session_state.proposta:
        with st.spinner("🤖 Agente Copywriter processando..."):
            st.session_state.proposta = rodar_agente("Copywriter", st.session_state.estrategia)
            st.rerun()
    
    with col1:
        st.markdown("#### Proposta Gerada:")
        st.text_area("Editar:", value=st.session_state.proposta, height=350)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 2
            st.rerun()
    with col2:
        if st.button("Continuar ➡️", use_container_width=True):
            st.session_state.step = 4
            st.rerun()

# ============================================
# ETAPA 4: HTML
# ============================================

elif st.session_state.step == 4:
    st.markdown("### 🎨 Agente Formatador - HTML")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_html"):
            st.session_state.html = ""
    
    if not st.session_state.html:
        with st.spinner("🤖 Agente Formatador processando..."):
            st.session_state.html = rodar_agente("HTML", st.session_state.proposta)
            st.rerun()
    
    with col1:
        st.markdown("#### HTML Gerado:")
        st.code(st.session_state.html[:2000] + "...", language="html")
        
        st.download_button(
            "📥 Baixar HTML",
            st.session_state.html,
            file_name="proposta.html"
        )
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 3
            st.rerun()
    with col2:
        if st.button("Continuar ➡️", use_container_width=True):
            st.session_state.step = 5
            st.rerun()

# ============================================
# ETAPA 5: VALIDACAO
# ============================================

elif st.session_state.step == 5:
    st.markdown("### ✅ Agente QA - Validacao")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_qa"):
            st.session_state.qa = ""
    
    if not st.session_state.qa:
        with st.spinner("🤖 Agente QA processando..."):
            st.session_state.qa = rodar_agente("QA", st.session_state.proposta)
            st.rerun()
    
    with col1:
        st.markdown("#### Validacao:")
        st.markdown(f"<div class='result-box'>{st.session_state.qa}</div>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 4
            st.rerun()
    with col2:
        if st.button("Continuar ➡️", use_container_width=True):
            st.session_state.step = 6
            st.rerun()

# ============================================
# ETAPA 6: WHATSAPP
# ============================================

elif st.session_state.step == 6:
    st.markdown("### 📱 Agente Closer - Mensagens WhatsApp")
    
    col1, col2 = st.columns([3, 1])
    
    with col2:
        if st.button("🔄 Refazer", key="redo_wa"):
            st.session_state.whatsapp = ""
    
    if not st.session_state.whatsapp:
        with st.spinner("🤖 Agente Closer processando..."):
            st.session_state.whatsapp = rodar_agente("Closer", st.session_state.proposta)
            st.rerun()
    
    with col1:
        st.markdown("#### Mensagens Geradas:")
        st.markdown(f"<div class='result-box'>{st.session_state.whatsapp}</div>", unsafe_allow_html=True)
        st.text_area("Copiar:", value=st.session_state.whatsapp, height=150)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ Voltar", use_container_width=True):
            st.session_state.step = 5
            st.rerun()
    with col2:
        if st.button("✅ Novo Cliente", use_container_width=True):
            st.session_state.step = 0
            st.session_state.dados = ""
            st.session_state.diagnostico = ""
            st.session_state.estrategia = ""
            st.session_state.proposta = ""
            st.session_state.html = ""
            st.session_state.qa = ""
            st.session_state.whatsapp = ""
            st.rerun()

st.markdown("---")
st.caption("Loumar - Sistema de Agentes Comerciais | Powered by Icarus")