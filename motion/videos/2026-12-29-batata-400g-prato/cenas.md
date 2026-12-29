# Cenas: batata-400g-prato

Nº 07 — 400g não é acompanhamento, é prato (ângulo 7). Número que ancora: 400g por R$ 29,90. Sem cortesia.

Motor: `motion/lib/editorial.py` (1080x1920, fundo chapado com grão, cabeçalho neutro "GRILLATO · ARAPONGAS / Nº / Cardápio Grillato", rodapé "@grillato_ofc · preços do Anota Aí e WhatsApp · Arapongas"). Inter Black/ExtraBold/Bold. Laranja só no preço e na virada; o CTA é sublinhado em branco.

## Telas

- **B — a virada: não é acompanhamento, é prato**
- **C — Arapongas, onde pedir, o que volta + CTA**

## Elementos (posição, texto, peso/tamanho, cor, palavra que dispara)

- `X0, 430), "BATATA", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)`
- `X0, 600), "EXTRA", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)`
- `X0, 770), "CROCANTE", "Black", 150, BRANCO, c.ap(w(2)) * k, 40)`
- `X0, 1000), "R$ 29,90", "Black", 170, LARANJA, mk["preco"], k)`
- `X0, 384), "BATATA EXTRA CROCANTE", "Black", 46, BRANCO, a, 20)`
- `X1, 384), "R$ 29,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")`
- `X0, 470), "400g", "Black", 300, BRANCO, c.ap(w(8)) * k, 45)`
- `X0, 840), "Isso não é", "ExtraBold", 80, CINZA, c.ap(w(12)) * k, 30)`
- `X0, 940), "acompanhamento…", "ExtraBold", 84, BRANCO, c.ap(w(13)) * k, 30)`
- `X0, 1100), "É PRATO.", "Black", 166, LARANJA, mk["virada"], k)`
- `X0, 480), "400g · é prato", "Bold", 40, CINZA, c.ap(C), 14)`
- `X0, 570), "Aqui em Arapongas,", "ExtraBold", 80, BRANCO, c.ap(w(18)), 30)`
- `X0, 680), "pedindo pelo", "ExtraBold", 64, CINZA, c.ap(w(20)), 30)`
- `780, "Anota Aí", None, w(22), tam=72)`
- `910, "WhatsApp", None, w(25), tam=72)`
- `X0, 1060), "ainda volta", "ExtraBold", 64, CINZA, c.ap(w(27)), 30)`
- `X0, 1150), "10%", "Black", 170, LARANJA, w(28))`
- `X0 + fonte("Black", 170).getlength("10%") + 30, 1235), "de cashback", "ExtraBold", 72, BRANCO, c.ap(w(32)), 30)`
- `["Pede", "pelo", "link", "da", "bio"], [33, 34, 35, 36, 37])`

A posição e o tempo exatos estão em `render.py`; o tempo de cada palavra está em `tempos.json`. A medição de margem roda em cada render ("fora da área segura: nenhuma").
