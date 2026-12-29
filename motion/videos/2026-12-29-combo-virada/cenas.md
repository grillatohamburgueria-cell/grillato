# Cenas: combo-virada

Nº 03 — Lanche da virada / Faz a conta (ângulo 3). Número que ancora: Combo pra 2 R$ 72,90 → R$ 7,29 de cashback.
Datas: só terça 29 e quarta 30/12, 18h30–22h (confirmadas). Não cita 31/12, 01/01 nem 02/01.

Motor: `motion/lib/editorial.py` (1080x1920, fundo chapado com grão, cabeçalho neutro "GRILLATO · ARAPONGAS / Nº / Cardápio Grillato", rodapé "@grillato_ofc · preços do Anota Aí e WhatsApp · Arapongas"). Inter Black/ExtraBold/Bold. Laranja só no preço e na virada; o CTA é sublinhado em branco.

## Telas

- **A — produto + preço + "pra fechar o ano"**
- **B — faz a conta: 10% de 72,90 = 7,29**
- **C — quando: só os dias confirmados + CTA**

## Elementos (posição, texto, peso/tamanho, cor, palavra que dispara)

- `X0, 430), "COMBO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)`
- `X0, 600), "GRILLATO", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)`
- `X0, 770), "PRA 2", "Black", 150, BRANCO, c.ap(w(3)) * k, 40)`
- `X0, 1000), "R$ 72,90", "Black", 170, LARANJA, mk["preco"], k)`
- `X0, 1240), "pra fechar o ano.", "ExtraBold", 72, CINZA, c.ap(w(12)) * k, 30)`
- `X0, 384), "COMBO GRILLATO PRA 2", "Black", 46, BRANCO, a, 20)`
- `X1, 384), "R$ 72,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")`
- `X0, 520), "Faz a conta:", "ExtraBold", 96, BRANCO, c.ap(w(15)) * k, 30)`
- `X0, 660), "pedindo pelo Anota Aí", "Bold", 48, CINZA, c.ap(w(19)) * k, 20)`
- `X0, 724), "ou pelo WhatsApp,", "Bold", 48, CINZA, c.ap(w(22)) * k, 20)`
- `X0, 860), "voltam", "ExtraBold", 96, BRANCO, c.ap(w(23)) * k, 30)`
- `X0, 990), "R$ 7,29", "Black", 220, LARANJA, mk["virada"], k)`
- `X0, 1250), "de cashback.", "ExtraBold", 96, BRANCO, c.ap(w(30)) * k, 30)`
- `X0, 470), "cashback de R$ 7,29 no Anota Aí e WhatsApp", "Bold", 36, CINZA, c.ap(C), 14)`
- `X0, 560), "A gente abre", "ExtraBold", 96, BRANCO, c.ap(w(33)), 30)`
- `X0, y), dia, "ExtraBold", 60, BRANCO, c.ap(w(k_dia)), 20)`
- `X0 + f.getlength(dia + "  "), y), data, "ExtraBold", 60, CINZA, c.ap(w(k_data)), 20)`
- `X1, y), "18h30–22h", "ExtraBold", 60, BRANCO, c.ap(w(50)), 20, anchor="ra")`
- `["Pede", "pelo", "link", "da", "bio"], [51, 52, 53, 54, 55])`

A posição e o tempo exatos estão em `render.py`; o tempo de cada palavra está em `tempos.json`. A medição de margem roda em cada render ("fora da área segura: nenhuma").
