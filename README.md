# Consulta IRPF e MEI

Chatbot em Python e Streamlit com dois modos de resposta. Perguntas frequentes
têm orientações revisadas e links. As demais podem ser pesquisadas nos PDFs
e nas páginas públicas importadas pelo aplicativo. A busca é local e não exige
chave de API.

## Rodar no Windows

Extraia o ZIP, abra a pasta do projeto no PowerShell e execute com Python 3.11
ou mais recente.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

No macOS e no Linux, use `python3 -m venv .venv` e substitua
`.\.venv\Scripts\python.exe` por `.venv/bin/python` nos dois últimos comandos.

## Usar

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

## Exercício e desafio

- Compare **O que é malha fina?** com **Quais documentos comprovam despesas
  médicas no IRPF 2026?**. Identifique qual resposta veio da base inicial e
  qual depende da recuperação de trechos.
- Adicione ao catálogo outro PDF de uma edição específica. Estenda o filtro
  de exercício para recuperá-lo somente no período correspondente.
