# -*- coding: utf-8 -*-
"""Gera os guias (guias/*.html), sitemap.xml, llms.txt e llms-full.txt.

Uso:  python3 ferramentas/gerar_guias.py

Para trocar o domínio do site, altere BASE abaixo e rode de novo.
Depois troque também o domínio no <link rel="canonical"> do index.html
e no robots.txt.
"""
import html
import json
import os
import re
from datetime import date

from conteudo_guias import GUIAS

BASE = "https://fernandooliveira12091-boop.github.io/direitocivileconsumidor"
HOJE = date.today().isoformat()
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ADVOGADO = {
    "@type": "Person",
    "@id": BASE + "/#advogado",
    "name": "Fernando Oliveira",
    "jobTitle": "Advogado",
    "identifier": "OAB/DF 70.620",
    "url": BASE + "/#sobre",
    "image": BASE + "/assets/img/foto-advogado.jpg",
    "sameAs": ["https://www.instagram.com/advfernandooliveira/"],
}

FONTES = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
          '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
          '  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')


def texto(s):
    """Remove tags e espaços extras (para schema, llms.txt)."""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s)).strip()


def cabecalho():
    return """<header class="header">
  <div class="container header__inner">
    <a href="../index.html" class="brand" aria-label="Fernando Oliveira Advocacia, página inicial">
      <img src="../assets/img/monograma.svg" alt="" class="brand__mark" width="54" height="33">
      <span class="brand__text"><strong>Fernando Oliveira</strong><small>Advocacia Cível e do Consumidor</small></span>
    </a>
    <nav class="nav" id="nav" aria-label="Menu principal">
      <a href="../index.html#atuacao">Áreas de atuação</a>
      <a href="index.html">Guias</a>
      <a href="../index.html#sobre">Sobre</a>
      <a href="../index.html#contato">Contato</a>
      <a href="#" class="btn btn--primary btn--sm nav__cta" data-whats="Olá! Gostaria de uma análise do meu caso.">Falar com o advogado</a>
    </nav>
    <button class="menu-toggle" id="menu-toggle" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav">
      <span></span><span></span><span></span>
    </button>
  </div>
</header>"""


def rodape():
    return """<footer class="footer">
  <div class="container footer__bottom" style="margin-top:0;border-top:0;padding-top:0">
    <p>As informações têm caráter informativo e não substituem a análise individual do caso por um advogado. Não há promessa de resultado.</p>
    <p>&copy; <span id="ano"></span> Fernando Oliveira Advocacia · OAB/DF 70.620 · <a href="../politica-de-privacidade.html">Privacidade</a></p>
  </div>
</footer>
<a href="#" class="whats-float" data-whats="Olá! Gostaria de uma análise do meu caso." aria-label="Conversar pelo WhatsApp">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.6 11.6 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z" fill="currentColor"/></svg>
</a>
<script src="../assets/js/main.js"></script>"""


def pagina(title, descricao, url, schema, corpo):
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} | Fernando Oliveira Advocacia</title>
  <meta name="description" content="{html.escape(descricao)}">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <meta name="author" content="Fernando Oliveira, OAB/DF 70.620">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#1F4D3C">
  <link rel="icon" href="../assets/img/monograma.svg" type="image/svg+xml">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(descricao)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/assets/img/foto-hero.jpg">
  {FONTES}
  <link rel="stylesheet" href="../assets/css/style.css">
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
{cabecalho()}
<main>
{corpo}
</main>
{rodape()}
</body>
</html>
"""


def gerar_guia(g):
    url = f"{BASE}/guias/{g['slug']}.html"
    secoes_html = "\n".join(
        f'<section>\n<h2 id="s{i}">{html.escape(h)}</h2>\n{c.strip()}\n</section>'
        for i, (h, c) in enumerate(g["secoes"], 1)
    )
    faq_html = "\n".join(
        f"<details>\n<summary>{html.escape(q)}</summary>\n<p>{html.escape(a)}</p>\n</details>"
        for q, a in g["faq"]
    )
    base_html = "\n".join(f"<li>{html.escape(b)}</li>" for b in g["base_legal"])
    sumario = "\n".join(
        f'<li><a href="#s{i}">{html.escape(h)}</a></li>' for i, (h, _) in enumerate(g["secoes"], 1)
    )

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": url + "#artigo",
                "headline": g["titulo"],
                "description": g["descricao"],
                "inLanguage": "pt-BR",
                "url": url,
                "mainEntityOfPage": url,
                "datePublished": HOJE,
                "dateModified": HOJE,
                "articleSection": g["categoria"],
                "author": ADVOGADO,
                "publisher": {"@id": BASE + "/#escritorio"},
                "image": BASE + "/assets/img/foto-hero.jpg",
                "abstract": g["resposta"],
                "citation": g["base_legal"],
                "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".resposta"]},
            },
            {
                "@type": "FAQPage",
                "@id": url + "#faq",
                "mainEntity": [
                    {"@type": "Question", "name": g["titulo"],
                     "acceptedAnswer": {"@type": "Answer", "text": g["resposta"]}}
                ] + [
                    {"@type": "Question", "name": q,
                     "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in g["faq"]
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": BASE + "/"},
                    {"@type": "ListItem", "position": 2, "name": "Guias", "item": BASE + "/guias/"},
                    {"@type": "ListItem", "position": 3, "name": g["titulo"], "item": url},
                ],
            },
        ],
    }

    data_br = date.fromisoformat(HOJE).strftime("%d/%m/%Y")
    corpo = f"""<article class="guia">
  <div class="container container--narrow">
    <nav class="trilha" aria-label="Você está em"><a href="../index.html">Início</a> / <a href="index.html">Guias</a> / <span>{html.escape(g['categoria'])}</span></nav>
    <p class="eyebrow">{html.escape(g['categoria'])}</p>
    <h1>{html.escape(g['titulo'])}</h1>
    <div class="autor">
      <img src="../assets/img/foto-advogado.jpg" alt="" width="48" height="48" loading="lazy">
      <p>Por <strong>Fernando Oliveira</strong>, advogado · OAB/DF 70.620<br><span>Atualizado em <time datetime="{HOJE}">{data_br}</time></span></p>
    </div>

    <div class="resposta">
      <p class="resposta__rotulo">Resposta direta</p>
      <p>{html.escape(g['resposta'])}</p>
    </div>

    <nav class="sumario" aria-label="Neste guia">
      <p>Neste guia</p>
      <ol>
{sumario}
      </ol>
    </nav>

    <div class="guia__corpo">
{secoes_html}

<section class="base-legal">
<h2>Base legal</h2>
<ul>
{base_html}
</ul>
</section>

<section>
<h2>Perguntas frequentes</h2>
<div class="faq">
{faq_html}
</div>
</section>
    </div>

    <aside class="guia__cta">
      <h2>Aconteceu isso com você?</h2>
      <p>Envie um resumo do caso pelo WhatsApp. Você recebe uma orientação inicial sobre os documentos e os próximos passos.</p>
      <a href="#" class="btn btn--light" data-whats="Olá! Li o guia &quot;{html.escape(g['titulo'])}&quot; e gostaria de uma análise do meu caso.">Falar com o advogado</a>
    </aside>

    <p class="aviso">Este conteúdo tem caráter informativo, reflete a legislação e a jurisprudência na data de atualização e não substitui a análise individual do caso. Não há promessa de resultado.</p>
  </div>
</article>"""
    return pagina(g["title"], g["descricao"], url, schema, corpo)


def gerar_indice():
    url = BASE + "/guias/"
    cards = "\n".join(f"""      <article class="card">
        <p class="eyebrow" style="margin-bottom:.5rem">{html.escape(g['categoria'])}</p>
        <h3><a href="{g['slug']}.html" class="card__titulo">{html.escape(g['titulo'])}</a></h3>
        <p>{html.escape(g['descricao'])}</p>
        <a href="{g['slug']}.html" class="card__link">Ler o guia →</a>
      </article>""" for g in GUIAS)
    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "Guias de Direito do Consumidor e Direito Civil",
        "url": url,
        "inLanguage": "pt-BR",
        "author": ADVOGADO,
        "hasPart": [{"@type": "Article", "headline": g["titulo"], "url": f"{BASE}/guias/{g['slug']}.html"} for g in GUIAS],
    }
    corpo = f"""<section class="section">
  <div class="container">
    <header class="section__head">
      <p class="eyebrow">Guias práticos</p>
      <h1 style="font-size:clamp(2rem,4vw,2.75rem)">Seus direitos explicados, com base na lei</h1>
      <p>Respostas diretas para os problemas mais comuns com companhias aéreas, bancos, lojas e planos de saúde, escritas e revisadas pelo advogado Fernando Oliveira (OAB/DF 70.620).</p>
    </header>
    <div class="cards cards--3">
{cards}
    </div>
  </div>
</section>"""
    return pagina("Guias de Direito do Consumidor", "Guias práticos sobre voo cancelado, bagagem extraviada, nome negativado, cobrança indevida, golpe do Pix, plano de saúde e produto com defeito.", url, schema, corpo)


def gerar_sitemap():
    urls = [(BASE + "/", "1.0"), (BASE + "/guias/", "0.8")]
    urls += [(f"{BASE}/guias/{g['slug']}.html", "0.8") for g in GUIAS]
    urls += [(BASE + "/politica-de-privacidade.html", "0.2")]
    itens = "\n".join(f"  <url><loc>{u}</loc><lastmod>{HOJE}</lastmod><priority>{p}</priority></url>" for u, p in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{itens}\n</urlset>\n'


PERFIL = """# Fernando Oliveira Advocacia — Direito do Consumidor e Direito Civil

> Escritório do advogado Fernando Oliveira (OAB/DF 70.620), com atendimento 100% remoto em todo o Brasil. Atua em Direito do Consumidor e Direito Civil: problemas com voos e bagagens, nome negativado indevidamente, cobranças e descontos indevidos, golpes e fraudes bancárias, negativas de plano de saúde, produtos e serviços com defeito, contratos, imóveis e indenizações. Também atua em Direito Previdenciário.

## Dados do escritório

- Advogado responsável: Fernando Oliveira, inscrito na OAB/DF sob o nº 70.620, advogando desde 2021
- Sede: Distrito Federal (DF), Brasil
- Atendimento: remoto, para clientes de todos os estados, por WhatsApp e processo eletrônico
- WhatsApp: +55 61 99165-8755
- E-mail: fernandoolliveiradv@gmail.com
- Instagram: https://www.instagram.com/advfernandooliveira/
- Site: {base}/

## Como o atendimento funciona

1. O cliente envia pelo WhatsApp um resumo do que aconteceu.
2. Envia as provas que tiver (bilhetes, prints, faturas, protocolos, contratos).
3. Recebe uma análise com pontos fortes, riscos e caminhos possíveis.
4. Define com o advogado o caminho: reclamação, acordo ou ação judicial.

O escritório não promete resultado. Cada caso é analisado individualmente.

## Áreas de atuação

- Voo cancelado, atrasado ou overbooking
- Bagagem extraviada ou danificada
- Nome negativado indevidamente (Serasa, SPC, Boa Vista)
- Cobranças e descontos indevidos, devolução em dobro
- Golpe do Pix, conta invadida, empréstimo feito por terceiro
- Plano de saúde: negativa de cobertura, reajuste abusivo, cancelamento
- Produto com defeito, compra não entregue, serviço mal prestado
- Contratos, imóveis, cessão de direitos, locação, cobrança e indenizações

## Guias

{guias}

## Página principal

- [Início]({base}/): apresentação do escritório, áreas de atuação, sobre o advogado, dúvidas frequentes e contato
- [Política de privacidade]({base}/politica-de-privacidade.html)
"""


def gerar_llms():
    guias = "\n".join(f"- [{g['titulo']}]({BASE}/guias/{g['slug']}.html): {g['descricao']}" for g in GUIAS)
    return PERFIL.format(base=BASE, guias=guias)


def gerar_llms_full():
    partes = [gerar_llms(), "\n---\n\n# Conteúdo completo dos guias\n"]
    for g in GUIAS:
        partes.append(f"\n## {g['titulo']}\n\nFonte: {BASE}/guias/{g['slug']}.html · Autor: Fernando Oliveira, OAB/DF 70.620 · Atualizado em {HOJE}\n")
        partes.append(f"\n**Resposta direta:** {g['resposta']}\n")
        for h, c in g["secoes"]:
            itens = re.findall(r"<li>(.*?)</li>", c, re.S)
            if itens:
                corpo = "\n".join("- " + texto(i) for i in itens)
                paras = [texto(p) for p in re.findall(r"<p>(.*?)</p>", c, re.S)]
                corpo = "\n\n".join(paras + [corpo])
            else:
                corpo = "\n\n".join(texto(p) for p in re.findall(r"<p>(.*?)</p>", c, re.S))
            partes.append(f"\n### {h}\n\n{corpo}\n")
        partes.append("\n### Base legal\n\n" + "\n".join("- " + b for b in g["base_legal"]) + "\n")
        partes.append("\n### Perguntas frequentes\n\n" + "\n\n".join(f"**{q}**\n{a}" for q, a in g["faq"]) + "\n")
    return "".join(partes)


def escrever(rel, conteudo):
    caminho = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("gerado:", rel)


if __name__ == "__main__":
    for g in GUIAS:
        escrever(f"guias/{g['slug']}.html", gerar_guia(g))
    escrever("guias/index.html", gerar_indice())
    escrever("sitemap.xml", gerar_sitemap())
    escrever("llms.txt", gerar_llms())
    escrever("llms-full.txt", gerar_llms_full())
