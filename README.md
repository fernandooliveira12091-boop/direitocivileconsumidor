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
