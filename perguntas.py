"""Respostas revisadas oferecidas na tela inicial."""

from fontes import DAS, DASN, IR, MALHA, MANUAL, MEI, RECEITA

CRUZADO = "MEI + IRPF"
EXERCICIO = "Exercício 2026 · ano-calendário 2025"
MANUAL_IR = ("Receita Federal · Perguntas e Respostas IRPF 2026", MANUAL)
LUCRO = ("Receita Federal · Pergunta 184 sobre rendimentos do MEI", MANUAL + "#page=104")
QUEM = ("Receita Federal · Quem deve declarar", RECEITA + "/quem")
PERGUNTAO = ("Simples Nacional · Perguntas e respostas do MEI",
             "https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/PerguntaoMEI.pdf")
NORMA = ("Receita Federal · Resolução CGSN nº 140, arts. 100 e 115",
         "https://normas.receita.fazenda.gov.br/sijut2consulta/link.action?idAto=92278")
GOV = "https://www.gov.br/pt-br/servicos/"
INSS = "https://www.gov.br/inss/pt-br/"
PATRIMONIO = RECEITA + "/preenchimento/manual-mir/patrimonio"

# Cada registro reúne a pergunta, a resposta exibida e os links para conferência.
PERGUNTAS = {
    CRUZADO: (
        ("Ter CNPJ como MEI obriga a declarar IRPF?",
         "Ter CNPJ como MEI, por si só, não obriga a declarar IRPF. Verifique os critérios "
         "da Receita aplicáveis à pessoa física, considerando os rendimentos do MEI e as "
         "demais fontes de renda. A DASN-SIMEI é uma declaração separada, da atividade empresarial.",
         (QUEM, ("Gov.br · DASN-SIMEI", DASN))),
        ("Como separar faturamento, lucro isento e rendimento tributável do MEI?",
         "Comece pela receita bruta da atividade. Apure o lucro com base nas despesas "
         "da empresa e identifique o que foi efetivamente distribuído ao titular. "
         "Sem escrituração contábil, calcule o limite de isenção aplicando sobre a receita "
         "bruta o percentual legal da atividade. Exemplos são **8% para comércio**, "
         "**16% para transporte de passageiros** e **32% para serviços em geral**, "
         "observadas as exceções. O percentual define um teto para o lucro distribuído "
         "isento. O excedente distribuído e o pró-labore têm tratamento tributável.",
         (LUCRO,)),
        ("Como declarar o lucro do MEI com escrituração contábil?",
         "A escrituração pode comprovar lucro superior ao limite calculado pela aplicação "
         "do percentual sobre a receita. Declare o lucro distribuído que se enquadra na "
         "isenção em **Rendimentos Isentos e Não Tributáveis**. Informe pró-labore e "
         "outros valores tributáveis, quando houver, em **Rendimentos Tributáveis Recebidos "
         "de Pessoa Jurídica**, identificando o CNPJ. Confira a pergunta 184 para o período.",
         (LUCRO,)),
        ("Como declarar rendimentos do MEI sem escrituração contábil?",
         "Se você tem comprovantes, reúna as receitas, as despesas da atividade e os valores "
         "pagos ao titular. A parcela distribuída dentro do limite de isenção vai em "
         "**Rendimentos Isentos e Não Tributáveis**. A parcela tributável recebida do MEI, "
         "inclusive pró-labore quando houver, vai em **Rendimentos Tributáveis Recebidos "
         "de Pessoa Jurídica**, com o CNPJ da empresa.",
         (LUCRO,)),
        ("O que fazer se faltam comprovantes de despesas do MEI?",
         "Tente recuperar notas, recibos e registros que identifiquem as despesas da "
         "empresa. Calcule a parcela isenta segundo as regras da Receita e use valores "
         "comprováveis para apurar o restante. Se os registros forem insuficientes para "
         "determinar o lucro ou os valores pagos ao titular, procure orientação contábil "
         "para apurar o caso antes de preencher as fichas.",
         (LUCRO,)),
    ),
    MEI: (
        ("Qual é o limite de faturamento do MEI e como calcular o proporcional?",
         "Para o MEI geral, o teto anual é **R$ 81.000**. No ano de abertura, multiplique "
         "**R$ 6.750** pelo número de meses de atividade até dezembro, incluindo o mês de "
         "abertura. Se abriu em julho, são seis meses e o teto proporcional é **R$ 40.500**. "
         "O MEI Caminhoneiro tem limite próprio.",
         (("Ministério do Empreendedorismo · Teto do MEI",
           "https://www.gov.br/memp/pt-br/teto-do-mei/"), NORMA)),
        ("O que acontece se o MEI ultrapassar o limite em até 20% ou acima de 20%?",
         "Até 20% de excesso sobre o teto aplicável, o desenquadramento normalmente "
         "produz efeitos em janeiro do ano seguinte. A DASN-SIMEI apura o tributo sobre "
         "o excesso. Acima de 20%, o desenquadramento retroage a janeiro do ano do "
         "excesso ou à abertura, se ocorreu no primeiro ano. Comunique o desenquadramento "
         "no Simples Nacional e confira os recolhimentos devidos.",
         (NORMA, PERGUNTAO)),
        ("Como emitir o DAS-MEI, o que está incluído e como parcelar atrasos?",
         "Gere a guia mensal no PGMEI. Para o MEI geral, ela inclui contribuição "
         "previdenciária e, conforme a atividade, ICMS e/ou ISS. Use o serviço de "
         "parcelamento para verificar débitos elegíveis. Quando estiverem inscritos em "
         "dívida ativa, confira o órgão responsável antes de negociar.",
         (("Sebrae · Emissão do DAS-MEI", DAS),
          ("Gov.br · Parcelar dívidas do MEI", GOV + "parcelar-imposto-mei"), PERGUNTAO)),
        ("Qual é o prazo e como enviar a DASN-SIMEI?",
         "Em situação normal, envie a declaração até **31 de maio** do ano seguinte. "
         "Selecione o ano-calendário, informe a receita bruta e indique se contratou "
         "empregado. Transmita a declaração e guarde o recibo. Em caso de baixa, consulte "
         "o prazo especial no serviço oficial.",
         (("Gov.br · Enviar a declaração anual", DASN),)),
        ("Quando o MEI precisa emitir nota fiscal?",
         "Em geral, a emissão é obrigatória para cliente com CNPJ, com exceções como "
         "a emissão de nota de entrada pelo destinatário quando cabível. Para consumidor "
         "pessoa física, há dispensa geral, observadas as hipóteses aplicáveis. Para "
         "serviços, use a NFS-e nacional quando precisar emitir. Para mercadorias, "
         "confira com a SEFAZ do estado o documento e o procedimento aplicáveis.",
         (PERGUNTAO, ("Gov.br · Emitir NFS-e nacional",
                       GOV + "emitir-nota-fiscal-de-servico-eletronica"))),
        ("Como contratar um funcionário pelo MEI e quais são os encargos?",
         "Registre a admissão no módulo MEI do eSocial e informe a folha mensal. No "
         "regime geral do MEI, a guia do eSocial inclui **3% de contribuição patronal**, "
         "**8% de FGTS** e a contribuição descontada do empregado. Considere também "
         "salário mínimo ou piso da categoria, férias e 13º.",
         (("eSocial · Manual Web MEI",
           "https://www.gov.br/esocial/pt-br/microempreendedor-individual/manual-web-mei"),)),
        ("Como conferir os CNAEs permitidos, alterar dados ou dar baixa no MEI?",
         "Confira a ocupação e seu CNAE no **Anexo XI da Resolução CGSN nº 140** antes "
         "de formalizar ou incluir uma atividade. Para atualizar dados ou encerrar o CNPJ, "
         "use o serviço correspondente no Gov.br. Após a baixa, confira a declaração "
         "de situação especial e os débitos pendentes.",
         (NORMA, ("Gov.br · Alterar dados do MEI",
                  GOV + "solicitar-alteracao-cadastral-do-microempreendedor-individual"),
          ("Gov.br · Dar baixa no MEI", GOV + "portal-do-empreendedor-quero-deixar-de-ser-mei"))),
        ("Qual é a carência dos benefícios do INSS para o MEI?",
         "**Incapacidade temporária:** em regra, 12 contribuições, com exceções para "
         "situações previstas pelo INSS. **Salário-maternidade:** a orientação atual do "
         "INSS dispensa carência e exige comprovar a qualidade de segurado. "
         "**Aposentadoria:** os requisitos dependem da idade, do histórico e da data "
         "de filiação. Consulte a simulação no Meu INSS para verificar seu caso.",
         (("INSS · Incapacidade temporária", INSS + "direitos-e-deveres/beneficios-por-incapacidade/auxilio-por-incapacidade-temporaria"),
          ("INSS · Salário-maternidade", INSS + "direitos-e-deveres/salario-maternidade/salario-maternidade"),
          ("INSS · Aposentadoria do MEI", INSS + "noticias/o-que-voce-precisa-saber-sobre-a-aposentadoria-do-mei"))),
    ),
    IR: (
        ("Quem deve declarar o IRPF no exercício 2026?",
         "Entre os critérios, estão rendimentos tributáveis acima de **R$ 35.584**, "
         "rendimentos isentos, não tributáveis ou tributados exclusivamente na fonte acima "
         "de **R$ 200 mil**, ou bens e direitos acima de **R$ 800 mil** no fim de 2025. "
         "Na bolsa, contam vendas acima de **R$ 40 mil** no ano ou ganhos líquidos "
         "sujeitos ao imposto. Existem outros critérios, inclusive para atividade rural "
         "e situações no exterior. Confira a lista completa antes de decidir.",
         (QUEM, MANUAL_IR)),
        ("Qual foi o prazo do IRPF 2026 e qual é a multa por atraso?",
         "O prazo regular terminou em **29 de maio de 2026**. Para quem estava obrigado "
         "a declarar, a multa é de 1% por mês-calendário ou fração sobre o imposto devido, "
         "com mínimo de **R$ 165,74** e limite de **20%** do imposto devido. Consulte a "
         "Receita para conferir eventuais prorrogações aplicáveis à sua situação.",
         (("Receita Federal · Prazo de entrega", RECEITA + "/prazo"), MANUAL_IR)),
        ("Como comparar a declaração simplificada e as deduções legais no IRPF 2026?",
         "Preencha os dados e compare o imposto ou a restituição calculados pelo programa. "
         "O desconto simplificado substitui as deduções legais e corresponde a 20% dos "
         "rendimentos tributáveis, limitado a **R$ 16.754,34**. Pelas deduções legais, "
         "confira despesas médicas elegíveis e comprovadas, sem teto global, educação "
         "elegível até **R$ 3.561,50 por pessoa** e **R$ 2.275,08 por dependente**. "
         "Ao incluir dependentes, confira também os rendimentos e bens deles.",
         (MANUAL_IR,)),
        ("Como declarar conta, poupança e investimentos no IRPF 2026?",
         "Use os informes de rendimentos e os registros da corretora. Na ficha de "
         "**Bens e Direitos**, selecione a categoria de cada ativo: conta, poupança, "
         "Tesouro Direto, ações, fundos imobiliários ou criptoativos. Os saldos ou custos "
         "e os rendimentos da aplicação são informações distintas. Confira os códigos, "
         "limites de informação e a tributação de vendas para cada ativo.",
         (("Receita Federal · Bens financeiros", PATRIMONIO + "/bens-financeiros"), MANUAL_IR)),
        ("Como declarar imóveis e veículos comprados, vendidos ou financiados no IRPF 2026?",
         "Use **Bens e Direitos** para registrar o bem e descrever a operação. "
         "Na compra, informe o custo de aquisição. Em financiamento garantido pelo "
         "próprio bem, em geral informe o total acumulado pago até 31 de dezembro. "
         "Na venda, identifique a operação na ficha e confira se precisa apurar ganho "
         "de capital. Use o manual para localizar a orientação específica do seu contrato.",
         (MANUAL_IR,)),
        ("Como consultar a restituição do IRPF 2026 e receber pelo Pix?",
         "Consulte os lotes e a situação no serviço **Meu Imposto de Renda**. Para "
         "receber por Pix, indique a chave CPF do titular da declaração vinculada a "
         "uma conta válida. Na ordem publicada para 2026, usar a pré-preenchida e "
         "optar pelo Pix dá prioridade sobre quem adotou apenas uma dessas opções, "
         "depois dos grupos com prioridade legal.",
         (("Receita Federal · Restituição", RECEITA + "/restituicao"),
          ("Receita Federal · Forma de pagamento e ordem de prioridade",
           "https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/perguntas-frequentes/imposto-de-renda/dirpf/restituicao/como"))),
        ("O que fazer em caso de malha fina ou erro que exige retificação?",
         "Abra o extrato no Meu Imposto de Renda e confira a pendência. Se houve erro "
         "e a retificação for permitida, envie uma declaração retificadora. Se os "
         "dados estão corretos, reúna os comprovantes e siga as instruções do extrato. "
         "Se já recebeu intimação, siga as orientações e o prazo do documento.",
         (("Receita Federal · Malha fiscal", MALHA),
          ("Receita Federal · Declaração retificadora", RECEITA + "/preenchimento/retificadora"))),
    ),
}
