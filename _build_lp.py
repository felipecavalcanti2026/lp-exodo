"""Gera as duas saidas da landing page do EXODO a partir de _src_head.html + _src_body.html.

  index.html          -> GitHub Pages (carrega Google Fonts por CDN)
  _artifact_lp.html   -> Artifact (sem <link> externo: a CSP bloqueia CDN de fonte;
                         cai na pilha de sistema, que o CSS ja preve)
"""
import pathlib
BASE = pathlib.Path(__file__).resolve().parent
head = (BASE/"_src_head.html").read_text(encoding="utf-8")
body = (BASE/"_src_body.html").read_text(encoding="utf-8")

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
 '<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;600;700;800'
 '&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">')

META = ('<meta name="description" content="Exodo — aplicativo brasileiro para parar de apostar '
        'ou de consumir pornografia. Cofre em reais, parceiro no WhatsApp e autoexclusao do gov.br.">')

pages = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>ÊXODO — pare de apostar</title>
{META}
{FONTS}
{head}
</head>
<body>
{body}
</body>
</html>
"""
(BASE/"index.html").write_text(pages, encoding="utf-8")

artifact = f"<title>ÊXODO</title>\n{head}\n{body}"
(BASE/"_artifact_lp.html").write_text(artifact, encoding="utf-8")
print("OK -> index.html", round(len(pages)/1024), "KB | _artifact_lp.html", round(len(artifact)/1024), "KB")
