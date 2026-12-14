import re
from pathlib import Path

import streamlit as st

from busca import coletar_portais, normalizar, pesquisar, resposta_revisada
from fontes import FONTES, IR, MANUAL, MEI, RECEITA
from perguntas import CRUZADO, EXERCICIO, PERGUNTAS

st.set_page_config(
    page_title="Consulta IRPF e MEI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)
PASTA_PROJETO = Path(__file__).resolve().parent
PASTAS_IMAGENS = (PASTA_PROJETO / "assets", PASTA_PROJETO / ".assets")

st.markdown(
    """
    <style>
    .stMainBlockContainer {
        max-width: 82rem;
        padding-top: 4.25rem;
    }
    .st-key-card_irpf, .st-key-card_mei {
        background: linear-gradient(150deg, #1b263b, #192637);
        border-radius: 0.8rem;
    }
    .st-key-card_irpf img, .st-key-card_mei img, .imagem-indisponivel {
        width: 100%;
        aspect-ratio: 2.55;
        object-fit: cover;
        background: #1b263b;
        border-radius: 0.6rem;
    }
    .st-key-descricao_irpf, .st-key-descricao_mei {
        min-height: 3rem;
        color: #b9c7d9;
    }
    .st-key-card_irpf button, .st-key-card_mei button {
        justify-content: flex-start;
        text-align: left;
    }
    .imagem-indisponivel {
        display: grid;
        place-items: center;
    }
    @media (max-width: 640px) {
        .stMainBlockContainer { padding-top: 3rem; }
        .st-key-descricao_irpf, .st-key-descricao_mei { min-height: 0; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "mensagens" not in st.session_state:
    st.session_state.mensagens = []
    st.session_state.trechos = []
    st.session_state.avisos = {}
    st.session_state.consultou = False


@st.cache_data(ttl=3600, show_spinner=False, max_entries=1)
def carregar():
    return coletar_portais()


with st.sidebar:
    st.subheader("🤖 Consulta IRPF e MEI")
    if st.button("↻ Nova consulta", key="nova_consulta", use_container_width=True):
        st.session_state.mensagens = []

    st.divider()
    nomes_temas = {IR: "Imposto de Renda (IRPF)", MEI: "Microempreendedor (MEI)"}
    tema = st.radio("Assunto da conversa", ["Todos", IR, MEI], key="tema",
                    format_func=lambda opcao: nomes_temas.get(opcao, opcao))

    st.divider()
    st.subheader("Fontes oficiais")
    if st.button("Consultar fontes online", use_container_width=True, type="primary"):
        carregar.clear()
        with st.spinner("Extraindo texto dos PDFs e das páginas públicas…"):
            trechos, avisos = carregar()
        # Preserve a versão local de cada fonte se a atualização dela falhar.
        st.session_state.trechos = trechos + [
            t for t in st.session_state.trechos if t.fonte.titulo in avisos
        ]
        st.session_state.avisos = avisos
        st.session_state.consultou = True
    if st.session_state.consultou:
        fontes_carregadas = {t.fonte for t in st.session_state.trechos}
        st.caption(f"{len(fontes_carregadas)} de {len(FONTES)} fontes online carregadas.")
    else:
        st.caption("Respostas revisadas disponíveis.")
    with st.expander("Fontes e cobertura"):
        for fonte in FONTES:
            st.link_button(f"{fonte.titulo} ({fonte.formato})", fonte.url)
            st.caption(fonte.contexto)
            if fonte.titulo in st.session_state.avisos:
                st.caption(st.session_state.avisos[fonte.titulo])


CARTOES = {
    IR: (
        "irpf", "ir_img", "📄 Guia Imposto de Renda (IRPF)",
        "Obrigatoriedade, deduções médicas e de educação, restituição e malha fina.",
        (
            ("Quem é obrigado a declarar o IRPF em 2026?",
             ((IR, "Quem deve declarar o IRPF no exercício 2026?"),)),
            ("Declaração Simplificada ou Completa?",
             ((IR, "Como comparar a declaração simplificada e as deduções legais no IRPF 2026?"),)),
            ("Quais despesas posso deduzir do imposto?",
             ((IR, "Como comparar a declaração simplificada e as deduções legais no IRPF 2026?"),)),
        ),
    ),
    MEI: (
        "mei", "mei_img", "🏪 Guia Microempreendedor (MEI)",
        "Limite de faturamento, emissão de notas, pagamento do DAS e lucro isento no IRPF.",
        (
            ("Qual o limite de faturamento anual do MEI?",
             ((MEI, "Qual é o limite de faturamento do MEI e como calcular o proporcional?"),)),
            ("Como declarar o lucro do MEI no Imposto de Renda?",
             ((CRUZADO, "Como separar faturamento, lucro isento e rendimento tributável do MEI?"),)),
            ("Como emitir nota fiscal e pagar o DAS mensal?",
             ((MEI, "Quando o MEI precisa emitir nota fiscal?"),
              (MEI, "Como emitir o DAS-MEI, o que está incluído e como parcelar atrasos?"))),
        ),
    ),
}


def responder(pergunta, referencias_faq=()):
    texto = normalizar(pergunta).rstrip("? ")
    grupos = PERGUNTAS if tema == "Todos" else (tema,)
    if not referencias_faq:
        referencias_faq = [
            (grupo, titulo)
            for grupo in grupos
            for titulo, _, _ in PERGUNTAS[grupo]
            if texto == normalizar(titulo).rstrip("? ")
        ]
    if referencias_faq:
        partes, fontes = [], []
        for grupo, titulo in referencias_faq:
            _, resposta, links = next(item for item in PERGUNTAS[grupo] if item[0] == titulo)
            if grupo in (IR, CRUZADO):
                resposta = f"**Referência: {EXERCICIO}.**\n\n{resposta}"
            if len(referencias_faq) > 1:
                resposta = f"**{titulo}**\n\n{resposta}"
            partes.append(resposta)
            fontes.extend(links)
        return "\n\n".join(partes), tuple(dict.fromkeys(fontes)), []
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
referencias_faq = ()
if not st.session_state.mensagens:
    st.title("Olá! Como posso guiar suas dúvidas hoje?")
    st.caption("Escolha um guia abaixo para começar ou digite sua dúvida no campo de texto.")
    temas_visiveis = list(CARTOES) if tema == "Todos" else [tema]
    for coluna, assunto in zip(st.columns(2), temas_visiveis):
        arquivo, nome_imagem, titulo, descricao, atalhos = CARTOES[assunto]
        with coluna, st.container(border=True, key=f"card_{arquivo}"):
            nomes = [
                f"{nome_imagem}.{extensao}"
                for extensao in ("jpeg", "jpg", "webp")
            ] + [f"{arquivo}.webp"]
            candidatos = [pasta / nome for nome in nomes for pasta in PASTAS_IMAGENS]
            imagem = next((caminho for caminho in candidatos if caminho.is_file()), None)
            if imagem:
                st.image(str(imagem), use_container_width=True)
            else:
                st.markdown(
                    '<div class="imagem-indisponivel">Imagem indisponível</div>',
                    unsafe_allow_html=True,
                )
            st.subheader(titulo)
            with st.container(key=f"descricao_{arquivo}"):
                st.write(descricao)
            for indice, (pergunta_rapida, referencias) in enumerate(atalhos):
                if st.button(f"💬 {pergunta_rapida}", key=f"atalho_{arquivo}_{indice}",
                             use_container_width=True):
                    escolha = pergunta_rapida
                    referencias_faq = referencias

    st.subheader("Perguntas frequentes")
    categorias = list(PERGUNTAS) if tema == "Todos" else [tema, CRUZADO]
    for categoria in categorias:
        with st.expander(categoria):
            if categoria in (IR, CRUZADO):
                st.caption(EXERCICIO)
            pergunta_faq = st.selectbox(
                "Escolha uma pergunta",
                [titulo for titulo, _, _ in PERGUNTAS[categoria]],
                index=None,
                placeholder="Selecione uma pergunta",
                key=f"faq_{categoria}",
            )
            if st.button("Ver resposta", key=f"responder_{categoria}",
                         disabled=pergunta_faq is None, use_container_width=True):
                escolha = pergunta_faq
                referencias_faq = ((categoria, pergunta_faq),)


if st.session_state.mensagens:
    st.title("Consulta IRPF e MEI")

for pergunta, resposta in st.session_state.mensagens:
    with st.chat_message("user"):
        st.text(pergunta)
    with st.chat_message("assistant"):
        mostrar_resposta(resposta)

digitada = st.chat_input("Digite sua dúvida sobre IRPF ou MEI aqui…", max_chars=500)
pergunta = digitada or escolha
if pergunta and pergunta.strip():
    pergunta = pergunta.strip()
    resposta = responder(pergunta, () if digitada else referencias_faq)
    st.session_state.mensagens.append((pergunta, resposta))
    st.rerun()
