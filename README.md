# 🤖 Assistente Virtual IRPF & MEI (ChatbotMEI)

Aplicação web interativa desenvolvida em Python e Streamlit que atua como um assistente especializado em dúvidas sobre **Imposto de Renda Pessoa Física (IRPF)** e **Microempreendedor Individual (MEI)**. 

🔗 **Acesse a aplicação online:** [consulta-irpf-mei.streamlit.app](https://consulta-irpf-mei.streamlit.app/)

---

## 🎯 Objetivo do Projeto

Oferecer respostas rápidas, precisas e fundamentadas exclusivamente em normativas oficiais, utilizando a arquitetura **RAG (Retrieval-Augmented Generation)** para mitigar alucinações do modelo de linguagem e citar as fontes utilizadas em cada orientação.

---

## 📚 Documentação e Fontes de Dados Utilizadas

A base de conhecimento do assistente é alimentada a partir de duas frentes principais de extração e consulta:

### 1. Documentos Oficiais (PDFs)
* **Receita Federal do Brasil:** Guias oficiais de *Perguntas e Respostas do IRPF* (Perguntão IRPF), normas de obrigatoriedade, deduções, prazos e regras de declaração.
* **Portal Sebrae:** Cartilhas técnicas, manuais de formalização, limites de faturamento anual, emissão de DAS-MEI e obrigações acessórias (DASN-SIMEI).

### 2. Consulta Web e Portais Governamentais
* **Portal do Empreendedor (`gov.br/empresas-e-negocios`):** Diretrizes atualizadas sobre abertura, alteração e baixa de MEI, além de benefícios previdenciários.
* **Portal Sebrae (`sebrae.com.br`):** Artigos e orientações práticas sobre gestão financeira e tributária para microempreendedores.
* **Receita Federal (`gov.br/receitafederal`):** Atualizações de tabelas de alíquotas e comunicados oficiais.

---

## 🏗️ Arquitetura e Tecnologias

O projeto utiliza um pipeline de processamento semântico e geração de respostas dividido nos seguintes módulos:

* **`app.py`**: Interface conversacional desenvolvida em **Streamlit**, gerenciando o histórico da sessão (`st.session_state`) e a interação com o usuário.
* **`fontes.py`**: Módulo responsável pela ingestão, leitura de arquivos PDF, coleta web e estruturação dos documentos de origem.
* **`busca.py`**: Motor de recuperação semântica (RAG) que realiza a fragmentação dos textos (*chunking*), indexação vetorial, busca de trechos relevantes e integração com o LLM (**Google Gemini**).
* **`requirements.txt`**: Lista de dependências do ecossistema Python necessárias para execução local e deploy no Streamlit Cloud.# Consulta IRPF e MEI

Chatbot em Python e Streamlit com dois modos de resposta. Perguntas frequentes
têm orientações revisadas e links. As demais podem ser pesquisadas nos PDFs
e nas páginas públicas importadas pelo aplicativo. 

## Como Usar

1. Abra o endereço local que o Streamlit informar.
2. Selecione o tema e experimente **Como emitir a guia DAS-MEI?**
3. Clique em **Consultar fontes online** para importar os documentos. Quando a
   importação terminar, pergunte **Quais despesas médicas são dedutíveis no
   IRPF 2026?**
4. Abra a fonte ao lado do trecho. Em PDFs, o link aponta para a página.

O histórico e os trechos ficam na sessão. A coleta consulta os endereços fixos
em `fontes.py` e respeita as regras disponíveis em `robots.txt`. Se uma fonte
falhar, as perguntas frequentes e as outras fontes continuam disponíveis.
O catálogo lista os portais, os tipos de documento e os erros de importação.
Nenhuma pergunta é enviada aos sites consultados.

## Como funciona

- `fontes.py` reúne endereços, escopo e respostas frequentes.
- `busca.py` lê os PDFs com pypdf e extrai conteúdo HTML com Beautiful Soup.
  A busca pontua trechos pela frequência de palavras em comum, dando mais peso
  a palavras raras no conjunto. A resposta mostra os trechos com suas fontes.
- `app.py` apresenta a conversa, filtra o tema e informa a cobertura temporal.

O manual de IRPF cobre o exercício de 2026, ano-calendário de 2025. A cartilha
do Sebrae é material de referência e pode trazer situações de edições anteriores.
A interface indica essa condição e não usa a cartilha para consultas explicitamente
datadas. Para manter a base atualizada, revise URLs, edições e textos em
`fontes.py`. PDFs digitalizados sem texto extraível exigem OCR prévio.
As respostas têm caráter informativo e não calculam obrigações individuais.

