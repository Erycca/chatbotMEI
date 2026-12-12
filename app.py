import re

import streamlit as st

from busca import coletar_portais, normalizar, pesquisar, resposta_revisada
from fontes import FONTES, IR, MANUAL, MEI, RECEITA

st.set_page_config(page_title="Consulta IRPF e MEI", page_icon="💬")
st.title("Consulta IRPF e MEI")
st.caption("Tire dúvidas com referências da Receita Federal, do Sebrae e do Gov.br.")

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []
    st.session_state.trechos = []
    st.session_state.avisos = {}
    st.session_state.consultou = False


@st.cache_data(ttl=3600, show_spinner=False, max_entries=1)
def carregar():
    return coletar_portais()


with st.sidebar:
    st.header("Configuração")
    tema = st.selectbox("Tema", ["Todos", IR, MEI])
    st.caption("Manual do IRPF: exercício 2026 · ano-calendário 2025.")
    if st.button("Consultar fontes online", use_container_width=True):
        carregar.clear()
        with st.spinner("Extraindo texto dos PDFs e das páginas públicas…"):
            trechos, avisos = carregar()
        # Preserve a versão local de cada fonte se a atualização dela falhar.
        st.session_state.trechos = trechos + [
            t for t in st.session_state.trechos if t.fonte.titulo in avisos
        ]
        st.session_state.avisos = avisos
        st.session_state.consultou = True
    fontes_carregadas = {t.fonte for t in st.session_state.trechos}
    if st.session_state.consultou:
        st.caption(f"{len(fontes_carregadas)} de {len(FONTES)} fontes disponíveis na sessão.")
    with st.expander("Fontes consultadas"):
        for fonte in FONTES:
            st.link_button(f"{fonte.titulo} ({fonte.formato})", fonte.url)
            st.caption(fonte.contexto)
            if fonte.titulo in st.session_state.avisos:
                st.caption(st.session_state.avisos[fonte.titulo])
    if st.button("Limpar conversa", use_container_width=True):
        st.session_state.mensagens = []

EXEMPLOS = {
    "Todos": ["MEI precisa declarar Imposto de Renda?", "Como emitir a guia DAS-MEI?"],
    IR: ["O que é malha fina?", "Como consultar minha restituição?"],
    MEI: ["Como emitir a guia DAS-MEI?", "Como entregar a DASN-SIMEI?"],
}


def responder(pergunta):
    texto = normalizar(pergunta)
    anos = set(re.findall(r"\b20[0-9]{2}\b", texto))
    exercicios = set(re.findall(r"\bexercicio\s+(?:de\s+)?(20[0-9]{2})\b", texto))
    calendarios = set(re.findall(r"\bano[- ]calendario\s+(?:de\s+)?(20[0-9]{2})\b", texto))
    anos_sem_rotulo = anos - exercicios - calendarios
    compativel = not (
        exercicios - {"2026"} or calendarios - {"2025"} or anos_sem_rotulo - {"2026"}
    )
    acervo = [
        t for t in st.session_state.trechos
        if t.fonte.url != MANUAL or compativel
    ]
    # Em consultas datadas, dispense guias gerais do MEI sem edição correspondente.
    if anos:
        acervo = [t for t in acervo if MEI not in t.fonte.temas]
    guia = resposta_revisada(pergunta, tema)
    if guia:
        resumo, links = guia
        return resumo, links, []
    trechos = pesquisar(pergunta, acervo, tema)
    if trechos:
        return ("Encontrei estes trechos nas fontes. Confira a página original para "
                "ver as condições e o período de aplicação.", (), trechos)
    if not compativel and tema != MEI:
        return ("O manual indexado é do exercício 2026, referente a 2025. "
                "Para outro período, consulte a edição correspondente no portal da Receita.",
                (("Receita Federal · Meu Imposto de Renda", RECEITA),), [])
    if anos and tema == MEI:
        return ("Não encontrei uma referência do MEI para o período informado. "
                "Consulte o serviço correspondente no portal oficial.", (), [])
    if not st.session_state.trechos:
        return ("Ainda não encontrei essa orientação na base inicial. Use **Consultar fontes "
                "online** na barra lateral para pesquisar os PDFs e as páginas dos portais.",
                (), [])
    return ("Não encontrei um trecho suficientemente relacionado. Reformule incluindo o "
            "assunto, como **dependentes no IRPF** ou **faturamento do MEI**.", (), [])


def mostrar_resposta(resposta):
    resumo, links, trechos = resposta
    st.markdown(resumo)
    for titulo, url in links:
        st.link_button(titulo, url)
    for trecho in trechos:
        local = f" · p. {trecho.pagina}" if trecho.pagina else ""
        with st.expander(f"{trecho.fonte.titulo}{local}", expanded=True):
            st.caption(trecho.fonte.contexto)
            st.text(trecho.texto)
            st.link_button("Abrir fonte", trecho.link)


escolha = None
if not st.session_state.mensagens:
    for coluna, exemplo in zip(st.columns(2), EXEMPLOS[tema]):
        if coluna.button(exemplo, use_container_width=True):
            escolha = exemplo

for pergunta, resposta in st.session_state.mensagens:
    with st.chat_message("user"):
        st.text(pergunta)
    with st.chat_message("assistant"):
        mostrar_resposta(resposta)

pergunta = st.chat_input("Digite sua pergunta sobre IRPF ou MEI", max_chars=500) or escolha
if pergunta and pergunta.strip():
    pergunta = pergunta.strip()
    resposta = responder(pergunta)
    st.session_state.mensagens.append((pergunta, resposta))
    st.rerun()
