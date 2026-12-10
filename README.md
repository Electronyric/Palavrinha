# Palavrinha

Código do jogo [jogopalavrinha.com](https://jogopalavrinha.com), publicado no Netlify.

## Publicar um post novo no blog

1. Criar `posts/AAAA-MM-DD.html` a partir de um post existente. Atualizar o
   título, a meta description, as tags Open Graph, a tag canonical
   (`https://jogopalavrinha.com/posts/AAAA-MM-DD`, sem `.html`) e o bloco
   `BlogPosting` no fim do `<head>`.
2. Escolher uma imagem do domínio público ou com licença livre (por exemplo,
   da [Wikimedia Commons](https://commons.wikimedia.org/)) e prepará-la:

   ```
   python scripts/preparar_imagem.py caminho/da/imagem.jpg AAAA-MM-DD
   ```

   O script grava `img/blog/AAAA-MM-DD.jpg` (imagem do post e `og:image`) e
   `img/blog/mini/AAAA-MM-DD.jpg` (cartão do blog), e mostra a largura e a
   altura a pôr na tag `<img>`. Precisa do Pillow (`pip install pillow`).
   Na legenda, indicar o autor, a licença e a ligação para a página da
   imagem, como nos outros posts. Não usar imagens de outros sites
   diretamente: os endereços mudam e as imagens deixam de aparecer.
3. Acrescentar o cartão do post no topo de `blog.html`, com o link
   `/posts/AAAA-MM-DD` e a miniatura `/img/blog/mini/AAAA-MM-DD.jpg`.
4. Atualizar o sitemap:

   ```
   python scripts/gerar_sitemap.py
   ```

5. Fazer commit e push. O Netlify publica automaticamente.

Os posts com data futura só entram no sitemap a partir desse dia.

## Estilos do blog

As páginas do blog usam `css/blog.css`, uma versão compilada das classes
Tailwind que as páginas usam. Se usares uma classe Tailwind que ainda não
exista nesse ficheiro, ela não terá efeito: acrescenta a regra a
`css/blog.css`.

## URLs

Os URLs públicos não têm `.html` (`/blog`, `/sobre`, `/posts/2025-10-21`).
As tags canonical, o sitemap e os links internos usam sempre esta forma.
