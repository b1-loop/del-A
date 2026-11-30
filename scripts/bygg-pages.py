"""Bygger docs/05-design/index.html (GitHub Pages) från prototyp.html."""
from pathlib import Path
d = Path(__file__).resolve().parent.parent / "docs" / "05-design"
src = (d / "prototyp.html").read_text(encoding="utf-8")
head = """<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head>
<body>
<!-- Genereras från prototyp.html med scripts/bygg-pages.py. Ändra inte här. -->
"""
(d / "index.html").write_text(head + src + "\n</body>\n</html>\n", encoding="utf-8")
print("index.html uppdaterad")
