"""Gera o sitemap.xml do Palavrinha a partir dos ficheiros do site.

Uso, na pasta do repositório:
    python scripts/gerar_sitemap.py

- Páginas principais: data do último commit do ficheiro (ou hoje, se tiver
  alterações por gravar).
- Posts do blog (posts/AAAA-MM-DD.html): data de publicação tirada do nome.
  Posts com data futura ficam de fora até ao dia em que são publicados.
- Os URLs usam a forma sem .html, a mesma das tags canonical.
"""
import datetime
import re
import subprocess
from pathlib import Path

SITE = "https://jogopalavrinha.com"
RAIZ = Path(__file__).resolve().parent.parent
PAGINAS = [
    "index.html",
    "blog.html",
    "dicas.html",
    "sobre.html",
    "contacto.html",
    "politica-de-privacidade.html",
    "creditos.html",
]
HOJE = datetime.date.today()


def git(*args):
    try:
        r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True, text=True, check=False)
        return r.stdout.strip()
    except FileNotFoundError:
        return ""


def data_da_pagina(ficheiro):
    if git("status", "--porcelain", "--", ficheiro):
        return HOJE.isoformat()
    return git("log", "-1", "--format=%cs", "--", ficheiro) or HOJE.isoformat()


def url_da_pagina(ficheiro):
    return f"{SITE}/" if ficheiro == "index.html" else f"{SITE}/{ficheiro[:-5]}"


entradas = []
for ficheiro in PAGINAS:
    if (RAIZ / ficheiro).exists():
        entradas.append((url_da_pagina(ficheiro), data_da_pagina(ficheiro)))

posts = []
for p in (RAIZ / "posts").glob("*.html"):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem):
        continue
    if datetime.date.fromisoformat(p.stem) > HOJE:
        continue
    posts.append((f"{SITE}/posts/{p.stem}", p.stem))
entradas += sorted(posts, reverse=True)

linhas = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for url, data in entradas:
    linhas += ["  <url>", f"    <loc>{url}</loc>", f"    <lastmod>{data}</lastmod>", "  </url>"]
linhas.append("</urlset>")

(RAIZ / "sitemap.xml").write_text("\n".join(linhas) + "\n", encoding="utf-8", newline="\n")
print(f"sitemap.xml: {len(entradas)} URLs ({len(posts)} posts)")
