"""Coleta dos portais e recuperação de trechos com a fonte original."""

import io
import math
import re
import unicodedata
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from urllib.robotparser import RobotFileParser

from bs4 import BeautifulSoup
from pypdf import PdfReader

from fontes import FONTES, IR, MEI, MANUAL, RESPOSTAS, Fonte

AGENTE = "ConsultaTributariaBot/1.0"
PORTAIS = {"www.gov.br", "sebrae.com.br", "www.sebrae.com.br",
           "meuatendimento.sebrae.com.br"}
IGNORAR = set("""
a ao aos as com como da das de do dos e ela ele em essa esse eu foi ha
isso ja me meu minha na nas no nos o os ou para pela pelo pode por qual
quais quando quanto que quem se ser seu sua tem um uma voce sobre
""".split()) - {"das"}


@dataclass(frozen=True)
class Trecho:
    texto: str
    fonte: Fonte
    pagina: int | None = None

    @property
    def link(self):
        if self.pagina:
            return f"{self.fonte.url}#page={self.pagina}"
        return self.fonte.url


def portal_permitido(url):
    endereco = urlsplit(url)
    return (endereco.scheme == "https" and endereco.netloc.lower() in PORTAIS)


class RedirecionamentoRestrito(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not portal_permitido(newurl):
            raise ValueError("Redirecionamento para fora dos portais permitidos.")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def baixar(url, max_bytes):
    if not portal_permitido(url):
        raise ValueError("Endereço fora dos portais permitidos.")
    with build_opener(RedirecionamentoRestrito()).open(
        Request(url, headers={"User-Agent": AGENTE}), timeout=12
    ) as resposta:
        dados = resposta.read(max_bytes + 1)
    if len(dados) > max_bytes:
        raise ValueError("Arquivo acima do limite de tamanho.")
    return dados


def normalizar(texto):
    sem_acentos = unicodedata.normalize("NFKD", texto.casefold())
    return "".join(c for c in sem_acentos if not unicodedata.combining(c))


def termos(texto):
    palavras = re.findall(r"[a-z0-9]+", normalizar(texto))
    return [p for p in palavras if len(p) > 2 and p not in IGNORAR and not p.isdigit()]


def dividir(texto, fonte, pagina=None):
    palavras = texto.split()
    for inicio in range(0, len(palavras), 100):
        janela = palavras[max(0, inicio - 20):inicio + 100]
        if len(janela) >= 14:
            yield Trecho(" ".join(janela), fonte, pagina)


def extrair(fonte, dados):
    if fonte.formato == "PDF":
        if not dados.startswith(b"%PDF-"):
            raise ValueError("O portal não retornou um PDF.")
        leitor = PdfReader(io.BytesIO(dados))
        for numero, pagina in enumerate(leitor.pages, start=1):
            if fonte.url == MANUAL and numero < 24:
                continue  # Capa, apresentação e sumário do manual de 2026
            yield from dividir(pagina.extract_text() or "", fonte, numero)
        return
    documento = BeautifulSoup(dados, "html.parser")
    artigo = documento.select_one("#content-core, article, main, [role=main]")
    if artigo is None:
        raise ValueError("Área de conteúdo não reconhecida.")
    for elemento in artigo.select("script, style, nav, footer, aside, form, button"):
        elemento.decompose()
    yield from dividir(artigo.get_text(" ", strip=True), fonte)


def coletar(fonte):
    origem = urlsplit(fonte.url).netloc
    regras = RobotFileParser()
    try:
        conteudo = baixar(f"https://{origem}/robots.txt", 512_000)
        regras.parse(conteudo.decode("utf-8", errors="replace").splitlines())
        if not regras.can_fetch(AGENTE, fonte.url):
            return [], "Coleta indisponível pelas regras do portal."
        trechos = list(extrair(fonte, baixar(fonte.url, 12_000_000)))
        return (trechos, "") if trechos else ([], "Nenhum texto extraído.")
    except (OSError, ValueError, RuntimeError) as erro:
        return [], f"Não foi possível importar ({type(erro).__name__})."
    except Exception as erro:
        # Um documento malformado pode falhar no leitor sem interromper os demais.
        return [], f"Falha na leitura ({type(erro).__name__})."


def coletar_portais():
    trechos, avisos = [], {}
    with ThreadPoolExecutor(max_workers=4) as executor:
        for fonte, (itens, erro) in zip(FONTES, executor.map(coletar, FONTES)):
            trechos.extend(itens)
            if erro:
                avisos[fonte.titulo] = erro
    return trechos, avisos


def resposta_revisada(pergunta, tema):
    pergunta = normalizar(pergunta)
    # Valores e prazos exigem uma fonte específica para a pergunta.
    if re.search(r"\b(valor|limite|prazo|vencimento|aliquota|quanto)\b|ate quando", pergunta):
        return None
    for temas, padrao, resposta, links in RESPOSTAS:
        if (tema == "Todos" or tema in temas) and re.search(padrao, pergunta):
            return resposta, links
    return None


def pesquisar(pergunta, acervo, tema="Todos", limite=3):
    consulta = set(termos(pergunta))
    if tema == "Todos":
        sinais_ir = {"irpf", "restituicao", "malha", "deducao", "dependente"}
        sinais_mei = {"mei", "dasn", "das", "simei", "cnpj"}
        tem_ir = bool(consulta & sinais_ir) or "imposto de renda" in normalizar(pergunta)
        tem_mei = bool(consulta & sinais_mei)
        if tem_ir != tem_mei:
            tema = IR if tem_ir else MEI
    consulta -= {"mei", "irpf", "imposto", "renda"}
    if not consulta:
        return []
    candidatos = [t for t in acervo if tema == "Todos" or tema in t.fonte.temas]
    contagens = [Counter(termos(t.texto)) for t in candidatos]
    frequencia = Counter(p for c in contagens for p in consulta.intersection(c))
    pesos = {p: math.log1p(len(candidatos) / (1 + frequencia[p])) for p in consulta}
    minimo = 1 if len(consulta) <= 2 else 2
    ranking = []
    for trecho, contagem in zip(candidatos, contagens):
        comuns = consulta.intersection(contagem)
        if len(comuns) >= minimo:
            nota = sum(pesos[p] * min(contagem[p], 3) ** 0.5 for p in comuns)
            ranking.append((nota, trecho))
    encontrados, usados = [], set()
    for _, trecho in sorted(ranking, key=lambda par: par[0], reverse=True):
        if trecho.link not in usados:
            encontrados.append(trecho)
            usados.add(trecho.link)
        if len(encontrados) == limite:
            break
    return encontrados
