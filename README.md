# Fernando Oliveira Advocacia — Direito Civil e do Consumidor

Site estático (HTML, CSS e JavaScript puro), em verde alpino e branco.

## Estrutura

```
index.html                   ← página principal
politica-de-privacidade.html
assets/css/style.css         ← cores e estilos (variáveis no topo)
assets/js/main.js            ← número do WhatsApp, menu e animações
assets/img/                  ← fotos e monograma
```

## Como editar

- **WhatsApp:** altere `WHATSAPP_NUMBER` em `assets/js/main.js`. Cada botão usa `data-whats="mensagem"` com o texto já preenchido.
- **Cores:** variáveis `--verde`, `--verde-escuro` etc. no topo de `assets/css/style.css`.
- **Textos:** direto no `index.html`.

## Publicação

Funciona em GitHub Pages ou Cloudflare Pages sem build: basta apontar para a raiz do repositório.

## GEO: otimização para assistentes de IA

O site está preparado para ser lido e citado por ChatGPT, Claude, Perplexity, Gemini e pelo AI Overview do Google.

| Arquivo | Função |
|---|---|
| `robots.txt` | Libera explicitamente os robôs das IAs (GPTBot, ClaudeBot, PerplexityBot, Google-Extended etc.) |
| `llms.txt` | Resumo do escritório e índice dos guias, no formato que as IAs leem |
| `llms-full.txt` | Conteúdo completo dos guias em texto puro |
| `sitemap.xml` | Lista de páginas para buscadores |
| `guias/` | Páginas com pergunta no título, resposta direta, base legal, FAQ e autor identificado |

Todas as páginas têm dados estruturados (schema.org): `LegalService`/`Attorney`, `Person` com a OAB, `FAQPage`, `Article` e `BreadcrumbList`.

### Novo guia ou mudança de texto

1. Edite `ferramentas/conteudo_guias.py`.
2. Rode `python3 ferramentas/gerar_guias.py`. Ele refaz os guias, o `sitemap.xml`, o `llms.txt` e o `llms-full.txt`.

### Endereço

O site fica em `https://consumidor.fernandooliveiraadvogado.com.br`, publicado pelo GitHub Pages (arquivo `CNAME`). É independente do site previdenciário: não há links nem arquivos compartilhados entre os dois.

Para mudar o endereço, troque `BASE` em `ferramentas/gerar_guias.py`, rode o gerador e substitua o endereço no `index.html`, no `robots.txt` e no `CNAME`.
