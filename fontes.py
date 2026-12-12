from dataclasses import dataclass

IR = "Imposto de Renda"
MEI = "MEI"
RECEITA = "https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda"
MANUAL = (
    "https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/"
    "publicacoes/perguntas-e-respostas/dirpf/p-r-irpf-2026-v1-00-2026-04-23.pdf"
)
SEBRAE = "https://meuatendimento.sebrae.com.br/sites/PortalSebrae/artigos/"
DAS = SEBRAE + "como-emitir-e-pagar-a-guia-das-mei%2Cf59c66691a847810VgnVCM1000001b00320aRCRD"
DASN = "https://www.gov.br/pt-br/servicos/declarar-receita-bruta-anual-para-o-mei"
MALHA = RECEITA + "/malha-fiscal/malha"
RESTITUICAO = RECEITA + "/restituicao/pedido"
CARTILHA = (
    "https://sebrae.com.br/content/dam/portal-sebrae/na/midias/"
    "documentos/pdfs/ebook_conheca-os-deveres-e-obrigacoes-do-MEI.pdf"
)

@dataclass(frozen=True)
class Fonte:
    titulo: str
    url: str
    temas: tuple[str, ...]
    formato: str
    contexto: str

FONTES = (
    Fonte("Receita Federal · Perguntas e Respostas IRPF 2026", MANUAL, (IR,), "PDF",
          "Exercício 2026, ano-calendário 2025"),
    Fonte("Sebrae · Deveres e obrigações do MEI", CARTILHA, (MEI,), "PDF",
          "Cartilha de referência. Confira valores, limites e prazos no portal oficial."),
    Fonte("Sebrae · Como emitir e pagar a guia DAS-MEI", DAS, (MEI,), "HTML",
          "Orientação sobre emissão e pagamento"),
    Fonte("Gov.br · Declaração anual do MEI", DASN, (MEI,), "HTML",
          "Serviço oficial da DASN-SIMEI"),
    Fonte("Receita Federal · Malha fiscal", MALHA, (IR,), "HTML",
          "Orientação geral"),
    Fonte("Receita Federal · Restituição", RESTITUICAO, (IR,), "HTML",
          "Orientação geral"),
)

# As respostas iniciais são revisadas e funcionam antes da primeira importação.
RESPOSTAS = (
    ((IR, MEI), r"\bmei\b.*\b(irpf|imposto de renda)\b|\b(irpf|imposto de renda)\b.*\bmei\b",
     "A DASN-SIMEI informa o faturamento da empresa. O titular do MEI também deve verificar "
     "se atende a algum critério de obrigatoriedade do IRPF como pessoa física. Consulte os "
     "critérios do exercício que você vai declarar.",
     (("Receita Federal · Quem deve declarar", RECEITA + "/quem"), ("Gov.br · DASN-SIMEI", DASN))),
    ((MEI,), r"\bdasn\b|declara(cao|r) anual|declarar.*faturamento",
     "Na DASN-SIMEI, informe a receita bruta do MEI no ano-calendário anterior e se houve "
     "contratação de empregado. Use o serviço oficial para preencher, transmitir e consultar "
     "as instruções de prazo, inclusive em caso de baixa.",
     (("Gov.br · Enviar a DASN-SIMEI", DASN),)),
    ((MEI,), r"\b(emitir|emissao|pagar|pagamento|gerar|segunda via)\b.*\b(das|guia|boleto)\b|\bdas[- ]mei\b",
     "Para emitir a guia mensal do MEI, acesse o PGMEI pelo Portal do Simples Nacional. "
     "Selecione o período que deseja pagar e gere a guia. O Sebrae reúne o passo a passo.",
     (("Sebrae · Como emitir e pagar o DAS-MEI", DAS),)),
    ((MEI,), r"^(o que [eé] (o )?)?das[?]?$",
     "O DAS-MEI é a guia usada para recolher mensalmente os tributos do MEI.",
     (("Sebrae · Guia DAS-MEI", DAS),)),
    ((IR,), r"malha (fina|fiscal)",
     "A Receita coloca a declaração em malha quando precisa analisar informações com mais "
     "detalhe. Consulte as pendências no serviço Meu Imposto de Renda para entender o que "
     "precisa ser corrigido ou comprovado.",
     (("Receita Federal · Malha fiscal", MALHA),)),
    ((IR,), r"\b(consultar|consulta|acompanhar|ver|recebi)\b.*restituicao",
     "Você pode consultar a situação da restituição pelo extrato da declaração no serviço "
     "Meu Imposto de Renda. O extrato ajuda a identificar por que o crédito ainda não ocorreu.",
     (("Receita Federal · Restituição", RESTITUICAO),)),
    ((IR,), r"quem (deve|precisa|e obrigado a) declarar|\b(preciso|devo) declarar\b",
     "A obrigação de entregar o IRPF depende dos critérios do exercício. A Receita considera "
     "situações como rendimentos, bens e direitos e atividade rural. Consulte a lista completa "
     "e os limites na página da Receita para o exercício correspondente.",
     (("Receita Federal · Quem deve declarar", RECEITA + "/quem"),)),
)
