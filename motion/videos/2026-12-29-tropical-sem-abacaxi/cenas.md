# Cenas: tropical-sem-abacaxi

Nº 01 — O Tropical que não tem abacaxi (ângulo 1). Número que ancora: 75 pedidos em 18 dias · R$ 26,90.

Motor: `motion/lib/editorial.py` (1080x1920, fundo chapado com grão, cabeçalho neutro "GRILLATO · ARAPONGAS / Nº / Cardápio Grillato", rodapé "@grillato_ofc · preços do Anota Aí e WhatsApp · Arapongas"). Inter Black/ExtraBold/Bold. Laranja só no preço e na virada; o CTA é sublinhado em branco.

## Telas

- **A — produto + preço**
- **B — a virada: não tem abacaxi**
- **C — o que tem (ficha que acumula)**
- **D — o número real + Arapongas + CTA**

## Elementos (posição, texto, peso/tamanho, cor, palavra que dispara)

- `X0, 430), "GRILLATO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)`
- `X0, 600), "TROPICAL", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)`
- `X0, 830), "R$ 26,90", "Black", 170, LARANJA, mk["preco"], k)`
- `X0, 380), "GRILLATO TROPICAL", "Black", 56, BRANCO, a, 20)`
- `X1, 380), "R$ 26,90", "ExtraBold", 56, BRANCO, a, 20, anchor="ra")`
- `X0, 560), "NÃO", "Black", 240, LARANJA, mk["virada"], k)`
- `X0, 840), "tem", "Black", 150, BRANCO, c.ap(w(10)) * k, 40)`
- `X0, 1000), "abacaxi.", "Black", 150, BRANCO, c.ap(w(11)) * k, 40)`
- `X0, 470), "sem abacaxi · o que vai:", "Bold", 40, CINZA, c.ap(C) * k, 14)`
- `y, txt, None, w(idx), a=k, tam=72); y += 140`
- `X0, 470), "o mais pedido da casa", "Bold", 40, CINZA, c.ap(D), 14)`
- `X0, 560), "75", "Black", 330, LARANJA, w(24))`
- `X0, 900), "pedidos", "ExtraBold", 96, BRANCO, c.ap(w(27)), 30)`
- `X0, 1010), "em 18 dias,", "ExtraBold", 96, BRANCO, c.ap(w(30)), 30)`
- `X0, 1130), "aqui em Arapongas.", "ExtraBold", 72, CINZA, c.ap(w(33)), 30)`
- `["Pede", "pelo", "link", "da", "bio"], [34, 35, 36, 37, 38])`

A posição e o tempo exatos estão em `render.py`; o tempo de cada palavra está em `tempos.json`. A medição de margem roda em cada render ("fora da área segura: nenhuma").
