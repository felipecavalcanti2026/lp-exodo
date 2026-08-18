# ÊXODO — landing page

Modelagem da landing page para o app de dois trilhos (apostas e pornografia).
Segue a linha estrutural do QUITTR, com conteúdo, provas e posicionamento próprios.

## Como editar

    _src_head.html   estilos
    _src_body.html   conteúdo e script
    python3 _build_lp.py

Gera `index.html` (GitHub Pages, com Google Fonts) e `_artifact_lp.html` (Artifact,
sem CDN de fonte — a CSP bloqueia; cai na pilha de sistema prevista no CSS).

Conferir com `node ../../../_tools/lpcheck.js "$PWD/index.html"` antes de publicar.

## O que está em aberto

- A área de prova social é um placeholder deliberado: preencher só depois do beta.
- Nome "Êxodo" é de trabalho — pendente de consulta ao INPI.
- Sem oferta comercial vigente: preços são proposta de escopo.

Preparado por Felipe Cavalcanti · Agosto de 2026
