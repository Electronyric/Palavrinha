"""Prepara a imagem de um post novo do blog.

Uso:  python scripts/preparar_imagem.py caminho/da/imagem.jpg AAAA-MM-DD

Grava img/blog/AAAA-MM-DD.jpg (no máximo 960 x 1000 px), para o post e para o
og:image, e img/blog/mini/AAAA-MM-DD.jpg (480 px), para o cartão em blog.html.
No fim mostra a largura e a altura a pôr na tag <img> do post.
Precisa do Pillow:  pip install pillow
"""
import re
import sys
from pathlib import Path

from PIL import Image

if len(sys.argv) != 3 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", sys.argv[2]):
    sys.exit(__doc__)

origem, data = Path(sys.argv[1]), sys.argv[2]
raiz = Path(__file__).resolve().parent.parent
grande = raiz / "img" / "blog" / f"{data}.jpg"
mini = raiz / "img" / "blog" / "mini" / f"{data}.jpg"
mini.parent.mkdir(parents=True, exist_ok=True)

im = Image.open(origem)
if im.mode in ("RGBA", "LA", "P"):
    im = im.convert("RGBA")
    fundo = Image.new("RGB", im.size, "white")
    fundo.paste(im, mask=im.split()[-1])
    im = fundo
else:
    im = im.convert("RGB")

im.thumbnail((960, 1000), Image.LANCZOS)
im.save(grande, "JPEG", quality=82, optimize=True, progressive=True)
pequena = im.copy()
pequena.thumbnail((480, 480), Image.LANCZOS)
pequena.save(mini, "JPEG", quality=76, optimize=True, progressive=True)

print(f"Gravado {grande.relative_to(raiz)} e {mini.relative_to(raiz)}")
print(f'Na tag <img> do post: src="/img/blog/{data}.jpg" width="{im.width}" height="{im.height}"')
