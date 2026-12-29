# Cenas: escolhe-voce-combo

Nº 10 — Escolhe você. Não, escolhe você (ângulo 10). Número que ancora: Combo Grillato pra 2, R$ 72,90.

Motor: `motion/lib/editorial.py` (1080x1920, fundo chapado com grão, cabeçalho neutro "GRILLATO · ARAPONGAS / Nº / Cardápio Grillato", rodapé "@grillato_ofc · preços do Anota Aí e WhatsApp · Arapongas"). Inter Black/ExtraBold/Bold. Laranja só no preço e na virada; o CTA é sublinhado em branco.

## Telas

- **A — produto + preço**
- **B — o diálogo do casal**
- **C — a virada + o que vem (ficha que acumula) + CTA**

## Elementos (posição, texto, peso/tamanho, cor, palavra que dispara)

- `X0, 430), "COMBO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)`
- `X0, 600), "GRILLATO", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)`
- `X0, 770), "PRA 2", "Black", 150, BRANCO, c.ap(w(3)) * k, 40)`
- `X0, 1000), "R$ 72,90", "Black", 170, LARANJA, mk["preco"], k)`
- `X0, 384), "COMBO GRILLATO PRA 2", "Black", 46, BRANCO, a, 20)`
- `X1, 384), "R$ 72,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")`
- `X0, 600), "— Escolhe você.", "ExtraBold", 96, BRANCO, c.ap(w(10)) * k, 30)`
- `X0, 760), "— Não,", "ExtraBold", 96, CINZA, c.ap(w(11)) * k, 30)`
- `X0, 880), "escolhe você.", "ExtraBold", 96, BRANCO, c.ap(w(13)) * k, 30)`
- `X0, 480), "Ninguém", "Black", 150, LARANJA, mk["virada"])`
- `X0, 650), "precisa escolher:", "ExtraBold", 72, BRANCO, c.ap(w(16)), 30)`
- `y, txt, None, w(idx), tam=64); y += 124`
- `["Pede", "pelo", "link", "da", "bio"], [31, 32, 33, 34, 35])`

A posição e o tempo exatos estão em `render.py`; o tempo de cada palavra está em `tempos.json`. A medição de margem roda em cada render ("fora da área segura: nenhuma").
