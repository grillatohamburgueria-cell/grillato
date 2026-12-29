# Cenas: cardapio-supremo

Nº 08 — Você não conta burger, você conta mensagem (ângulo 8). Fecho com Supremo Duplo R$ 42,90.

Motor: `motion/lib/editorial.py` (1080x1920, fundo chapado com grão, cabeçalho neutro "GRILLATO · ARAPONGAS / Nº / Cardápio Grillato", rodapé "@grillato_ofc · preços do Anota Aí e WhatsApp · Arapongas"). Inter Black/ExtraBold/Bold. Laranja só no preço e na virada; o CTA é sublinhado em branco.

## Telas

- **B — o problema: 20 mensagens (riscado)**
- **C — a virada: o pedido sai pronto (passos acumulam)**
- **D — fecho com o Supremo Duplo**

## Elementos (posição, texto, peso/tamanho, cor, palavra que dispara)

- `X0, 430), "GRILLATO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)`
- `X0, 600), "SUPREMO", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)`
- `X0, 770), "DUPLO", "Black", 150, BRANCO, c.ap(w(2)) * k, 40)`
- `X0, 1000), "R$ 42,90", "Black", 170, LARANJA, mk["preco"], k)`
- `X0, 384), "GRILLATO SUPREMO DUPLO", "Black", 46, BRANCO, a, 20)`
- `X1, 384), "R$ 42,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")`
- `X0, 520), "Pedir não precisa de", "ExtraBold", 80, CINZA, c.ap(w(11)) * k, 30)`
- `X0, 640), "20", "Black", 330, BRANCO, c.ap(w(12)) * k, 45)`
- `X0, 1000), "mensagens.", "Black", 130, BRANCO, c.ap(w(13)) * k, 40)`
- `X0, 480), "No link da bio,", "ExtraBold", 80, BRANCO, c.ap(w(17)) * k, 30)`
- `X0, 580), "o pedido sai", "ExtraBold", 80, CINZA, c.ap(w(20)) * k, 30)`
- `X0, 690), "PRONTO.", "Black", 166, LARANJA, mk["virada"], k)`
- `960, "1 · Escolhe", None, w(22), a=k, tam=64)`
- `1080, "2 · Confirma", None, w(23), a=k, tam=64)`
- `1200, "3 · Volta", "10% de cashback", w(26), w(31), a=k, tam=64)`
- `X0, 470), "escolhe · confirma · 10% de cashback", "Bold", 40, CINZA, 1, 0)`
- `X0, 560), "Delivery em Arapongas.", "ExtraBold", 72, BRANCO, c.ap(w(34)), 30)`
- `X0, 720), "SUPREMO", "Black", 150, BRANCO, w(35))`
- `X0, 890), "DUPLO", "Black", 150, BRANCO, w(36))`
- `X0, 1110), "R$ 42,90", "Black", 150, LARANJA, w(36))`
- `["Pelo", "link", "da", "bio"], [37, 38, 39, 40])`

A posição e o tempo exatos estão em `render.py`; o tempo de cada palavra está em `tempos.json`. A medição de margem roda em cada render ("fora da área segura: nenhuma").
