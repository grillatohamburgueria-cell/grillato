# Revisão: O Tropical que não tem abacaxi (ângulo 1)

Skills usadas: `revisao-frame-a-frame` e `checagem-de-fatos` (revisor). Nada publicado.

## Rodada 1 — grillato_tropical_sem_abacaxi_v2.mp4
Veredito: **REPROVADO** (12 itens)

### Medições
- **Técnico (ffprobe):** 1080x1920, 30/1 fps, H.264 High yuv420p, AAC 44,1 kHz (~179 kb/s), 15,00 s, 450 frames, `moov` antes de `mdat` (faststart). OK.
- **MP4 x render.py:** 46 frames-chave renderizados de novo pelo `render.py` (sem grão) e comparados ao MP4: diferença média de 2,2–2,5 níveis, que é só o grão. Isso confirma que o MP4 é este `render.py` e que os tempos de entrada abaixo são os do vídeo.
- **Frames:** os 450 frames foram varridos por script (caixa do conteúdo, faixas de laranja, quadros vazios, cortes). Pranchas vistas: grade de 0,5 s, #46–61 (preço), #84–99, #146–161, #274–289 (trocas de tela) e #380–395 (CTA).
- **Margem:** o conteúdo vai de x 96 a 982 e de y 244 a 1585 em todos os frames, inclusive no pop do preço (x mín. 95) e do "NÃO". Cumpre 80–1000 / 200–1620 e também a área do BRIEF (96–984 / 220–1600). OK.
- **Laranja:** um elemento por tela até 13,70 s. De 13,70 s ao fim, são dois elementos: "75" (y 630–871) e o fio do CTA (y 1522–1527). Ver item 6.
- **Texto × voz (primeiro frame visível × `tempos.json`):** GRILLATO +33 ms · TROPICAL +26 · **R$ 26,90 −747 (contra "noventa.")** · E não… +24 · NÃO +15 · tem +17 · abacaxi. +7 · **"sem abacaxi · o que vai:" −34 (contra "É")** · Cheddar +22 · Bacon +4 · Dupla maionese especial +10 (contra "especial,") · 100g de batata +30 · **"o mais pedido da casa" −50 (contra "Setenta")** · **75 −613 (contra "cinco")** · pedidos 0 · em 18 dias, +27 · aqui em Arapongas. +13 · Pede +26 · pelo +23 · link +27 · da +30 · bio +10.
- **Gancho:** produto em 0,033 s e preço em 1,733 s. OK (mas ver item 1).
- **Pausa antes do preço:** `silencedetect` (−35 dB) em `voz_final.wav` mede 1,202 → 1,702 s = **0,500 s**. A −30 dB dá 0,527 s e a −40 dB, 0,469 s. OK. Na pausa, a música fica em −30,6 dBFS RMS, igual ao nível dela no resto (−31,4 dBFS).
- **Efeitos sonoros (resíduo mix − voz):** só 3 transientes: 1,720 s (preço 1,702, +18 ms), 3,261 s (virada 3,243, +18 ms) e 12,825 s (CTA 12,807, +18 ms). Todos dentro de ±50 ms da marca, mas ver item 7.
- **Fonte:** só Inter (Black, ExtraBold e Bold). Sem gradiente, sem pílula, e o CTA é uma linha sublinhada. Regra 10 OK.

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Grillato Tropical R$ 26,90 | voz 0–3,0 s; tela A; topo | Tabela: Tropical R$ 26,90 (Anota Aí e WhatsApp) | — |
| 2 | Não tem abacaxi; cheddar, bacon, dupla maionese especial, 100g de batata | voz 3,2–9,3 s; ficha | Tabela, linha do Tropical. A batata compõe o item (regra 1) | — |
| 3 | 75 pedidos em 18 dias; "o mais pedido da casa" | voz 9,35–11,6 s; tela D | Tabela: "O mais pedido (75 em 18 dias)" | — |
| 4 | Arapongas; "Pede pelo link da bio" | voz 11,7–13,9 s; rodapé | Marca + canais (Anota Aí no link da bio) | — |
| 5 | R$ 26,90 sem canal, e o Tropical tem preço pendente no iFood (R$ 28,90) | 1,733 s ao fim | Regra 4. **DEFEITO** | item 8 |
| 6 | Armadilhas: cortesia, Classic Bacon, frases da regra 9, cashback com iFood/Keeta, desconto, frete, prazo, horário | peça inteira | Nenhuma ocorrência | — |
| 7 | Teste do genérico (regra 8) | — | Passa: "sem abacaxi", 75 em 18 dias, Arapongas | — |
| 8 | `legenda.md`, `roteiro.md`, `cenas.md` | pasta | **Não existem**: a legenda não pôde ser checada | item 12 |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 1,733 s (#52) | "R$ 26,90" aparece inteiro em "vinte" (1,739 s), 747 ms antes da última palavra que ele mostra ("noventa.", 2,480 s). | Sincronia (texto com várias palavras só entra na última) | (a) Animador: pop do preço em 2,480 s, ou "R$ 26" em "seis" (2,137 s) e ",90" em "noventa" (2,480 s). (b) Voz-som: tirar as reticências de "Tropical..." (hoje 675 ms) para o preço fechar perto de 2,0 s, mantendo a pausa medida em 0,50 s. Se o Diretor preferir o pop na 1ª palavra do preço, isso precisa ser registrado como exceção no BRIEF. | voz-som + animador (Diretor decide a exceção) |
| 2 | 9,367 s (#281) | "75" entra em "Setenta" (9,35 s), 613 ms antes de "cinco" (9,98 s). | Sincronia | Pop do "75" em `w(26)` = 9,980 s. | animador |
| 3 | 2,93–3,27 s (#88–#97) | Quadro vazio: a tela A sai em 2,83–3,00 s. #90 tem só o cabeçalho e o rodapé, e #91–#97 (233 ms) só o resumo de 56 px. "E não…" entra em 3,267 s. São 10 frames sem conteúdo central. | Quadros vazios / BRIEF estilo 3 | Trocar B para `w(8)` = 3,243 s, com a saída de A em 3,06–3,24 s cruzando com a entrada do resumo e de "E não…". No máximo 1 frame sem texto central. | animador |
| 4 | 5,03–5,30 s (#151–#159) | Quadro vazio: o bloco "NÃO tem abacaxi." sai em 4,90–5,08 s e, por 9 frames (300 ms), só fica o rótulo cinza de 40 px, até "Cheddar" entrar em 5,333 s. | Quadros vazios | Manter a tela B até `w(13)` = 5,311 s (saída em 5,13–5,31 s), com o rótulo e "Cheddar" entrando juntos em 5,311 s. Isso também resolve o item 9. | animador |
| 5 | 9,23–9,33 s (#277–#280) | Quadro vazio de 4 frames entre a ficha e a tela D. Com o item 2 corrigido, ele cresceria até 9,98 s. | Quadros vazios | Manter a ficha até 9,98 s (saída em 9,80–9,98 s), com o rótulo e o "75" entrando em 9,98 s. | animador |
| 6 | 13,70–14,97 s (#411–#449) | Dois laranjas na tela: "75" e o fio do CTA (6 px, y 1522–1527). | BRIEF estilo 2 (1 laranja por tela além do preço) | Fio do CTA em branco `#f4ece6`, ou o "75" volta a branco quando o fio desenha (13,69 s). Como o fio vem de `lib/editorial.py` (`cta()`, cor=LARANJA), isso vale para os 5 vídeos. | animador |
| 7 | 3,261 s | O efeito da virada cai sobre "E não…" (cinza, 80 px, 46% de opacidade no frame #98). O "NÃO" laranja, que é a virada visual, entra 506 ms depois (3,767 s), sem som. | BRIEF estilo 5 (som na virada) + aprendizado 29/12 (opacidade no frame do efeito) | Rodar o pipeline com `--virada 9` (efeito em 3,752 s, junto do pop do "NÃO"), ou fazer o "NÃO" entrar em 3,243 s. Medir a opacidade do elemento no frame do efeito (≥ 90%). | voz-som |
| 8 | 1,733 s ao fim | O preço R$ 26,90 aparece sem canal. No Tropical o risco é real: o Rodrigo citou R$ 28,90 no iFood, ainda sem confirmação. | CONTEXTO regra 4 | Narração do CTA: "Pede pelo link da bio ou no WhatsApp". Na tela, abaixo do CTA, em Bold 36 cinza: "R$ 26,90 no Anota Aí e no WhatsApp", entrando só depois de "WhatsApp" na voz. Não citar iFood nem Keeta. | Diretor (decide) + roteirista + voz-som + animador |
| 9 | 5,100 s e 9,300 s | Os rótulos "sem abacaxi · o que vai:" e "o mais pedido da casa" entram 34 ms e 50 ms antes da voz ("É" 5,134 s; "Setenta" 9,35 s), fora da tolerância de 33 ms. | Sincronia | Entrar com a palavra (resolvido pelos itens 4 e 5). | animador |
| 10 | 5,33–9,27 s | Tela C: a ficha ocupa y 587–1096, e y 1100–1540 fica vazio (440 px, 32% da área útil) por 4 s. | Espaçamento | Passo da ficha de 140 para 200 px (linhas em y 570/770/970/1170) e manter 72 px (a linha "Dupla maionese especial" já vai até x 981). | animador |
| 11 | 0,000 s (#0) | O 1º frame tem só o cabeçalho e o rodapé, porque "GRILLATO" entra em #1. Esse frame pode virar a capa. | Gancho / capa | Desenhar "GRILLATO" já opaco no frame #0 (a palavra começa em 0,000 s). | animador |
| 12 | — | A pasta não tem `roteiro.md`, `cenas.md` nem `legenda.md` (exigidos pelo BRIEF), e a legenda não foi checada. | BRIEF (pasta de trabalho) | Entregar os três arquivos. A legenda passa pela `checagem-de-fatos` na rodada 2. | roteirista + social-midia |

## Rodada 2 — grillato_tropical_sem_abacaxi_v3.mp4
Veredito: **REPROVADO** (7 itens). Decisões (a), (b) e (c) do Diretor aplicadas, conforme o `BRIEF.md`.

### Medições
- **Técnico:** 1080x1920, 30 fps, H.264 High yuv420p, AAC 44,1 kHz, 15,00 s, 450 frames, faststart (`moov` em 36, `mdat` em 17525). OK.
- **MP4 × render.py:** 20 frames-chave renderizados em seco (sem grão) diferem do MP4 em 2,19–2,46 níveis de média (só grão). Os tempos abaixo valem para o vídeo.
- **Frames:** 450 frames varridos por script; pranchas vistas: grade de 0,5 s, #90–#99, #148–#161, #274–#283.
- **Margem:** conteúdo em x 96–984 e y 244–1585 em todos os frames (pop do "75" em x 95 no código, 96 no MP4). OK.
- **Laranja:** 1 bloco por tela em todos os frames (preço #52–#91, "NÃO" #98–#148, "75" #281–#449). Sublinhado do CTA branco. OK.
- **Texto × voz:** GRILLATO #0 · TROPICAL +26 ms · R$ 26,90 −6 ms contra "vinte" (exceção a) · NÃO +24 · tem +17 · abacaxi. +7 · **rótulo C −34 ("É") / −211 ("cheddar")** · Cheddar +22 · Bacon +4 · Dupla maionese especial +10 · 100g de batata +28 · **rótulo D −46 ("Setenta")** · 75 +21 (exceção a) · pedidos +3 · em 18 dias, +30 · aqui em Arapongas. +11 · Pede +26 · pelo +27 · link +29 · da +30 · bio +8.
- **Pausa:** 0,500 s a −35 dB (0,527 a −30; 0,468 a −40) em `voz_final.wav`. OK.
- **Efeitos:** 1,720 s (preço), 3,262 s ("NÃO" 100% opaco em #98, 3,267 s) e 12,826 s (CTA). Nenhum outro. OK.
- **Fonte:** só Inter; sem gradiente nem pílula. OK.

**Causa comum dos quadros vazios (os 5 vídeos):** no `render.py`, as trocas são `w(k) - .05` e a `saida()` da tela anterior termina nesse instante, mas o elemento novo só aparece no frame seguinte à palavra (ou mais tarde). Resultado: 3 a 5 frames sem texto central em cada troca. Correção pedida (vale para todos): a saída da tela anterior termina **no 1º frame visível do elemento novo** (ex.: `B = ceil(w(k)*30)/30`, saída de 0,10 s terminando em B, ou corte seco nesse frame). Critério de aceite: no máximo 1 frame com a faixa y 470–1400 abaixo de 3.000 px claros (lum > 60).
**Resumo do topo em corte seco (os 5 vídeos):** o resumo usa `c.ap(B - .1, .24)` dentro do `else`, então só é desenhado a partir de B e salta de 0 para 83–88% de opacidade em 1 frame. Correção: desenhar o resumo fora do `if t < B` a partir de `B - .1` (não colide com a tela A: resumo até y 449, tela A a partir de y 465), ou usar `c.ap(B, .18)`.

### Conferência da rodada 1
| # R1 | Situação | Medida na v3 |
|---|---|---|
| 1 | OK | Exceção (a): preço visível em 1,733 s, "vinte" em 1,739 s (−6 ms, dentro de 1 frame) |
| 2 | OK | "75" em 9,367 s, "Setenta" em 9,346 s (+21 ms, exceção a) |
| 3 | **NÃO CORRIGIDO** | #93–#97 (3,100–3,233 s): 5 frames sem texto central; "NÃO" entra em #98 |
| 4 | **NÃO CORRIGIDO** | #150–#153 vazios e #154–#159 só com o rótulo cinza de 40 px: 10 frames (333 ms) até "Cheddar" (#160) |
| 5 | **PARCIAL** | #276–#279 (9,200–9,300 s) vazios e #280 só com o rótulo: 5 frames |
| 6 | OK | Sublinhado branco; 1 laranja por tela |
| 7 | OK | Efeito em 3,262 s; "NÃO" 100% opaco em 3,267 s |
| 8 | OK no vídeo (decisão b) | Rodapé com o canal desde #0. A legenda continua sem canal: item 6 abaixo |
| 9 | **NÃO CORRIGIDO** | Rótulo C em 5,100 s (−34 ms contra "É"); rótulo D em 9,300 s (−46 ms contra "Setenta") |
| 10 | **NÃO CORRIGIDO** | Ficha ainda em passo de 140 px (y 600–1089); y 1090–1540 vazio (450 px) por 3,9 s |
| 11 | OK | GRILLATO 100% no frame #0 |
| 12 | OK | `roteiro.md`, `cenas.md` e `legenda.md` entregues; a legenda foi checada (item 6) |

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Grillato Tropical R$ 26,90 | tela A, resumo, legenda | Tabela, Tropical R$ 26,90 | — |
| 2 | Sem abacaxi; cheddar, bacon, dupla maionese especial, 100g de batata | telas B e C, legenda | Tabela, linha do Tropical | — |
| 3 | 75 pedidos em 18 dias; o mais pedido da casa | tela D, legenda | Tabela: "O mais pedido (75 em 18 dias)" (vídeo datado: período opcional) | — |
| 4 | Preços do Anota Aí e WhatsApp; link da bio; Arapongas | rodapé, CTA | Fatos confirmados + Canais | — |
| 5 | Legenda: "Grillato Tropical, R$ 26,90." sem canal; o canal só aparece ligado ao cashback | legenda.md, linha 1 | Regra 4; risco real (R$ 28,90 no iFood pendente). **DEFEITO** | item 6 |
| 6 | Armadilhas (cortesia, Classic Bacon, regra 9, cashback com iFood/Keeta, desconto, frete, prazo, horário) | vídeo + legenda | Nenhuma | — |
| 7 | Teste do genérico | — | Passa (sem abacaxi, 75 em 18 dias, Arapongas) | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 3,100–3,233 s (#93–#97) | 5 frames sem texto central entre a tela A e o "NÃO". | Quadros vazios (R1 item 3) | Saída de A terminando em #98 (3,267 s), ver causa comum. Máx. 1 frame vazio. | animador |
| 2 | 5,000–5,300 s (#150–#159) | 10 frames: 4 vazios e 6 só com o rótulo de 40 px, até "Cheddar" em #160. | Quadros vazios (R1 item 4) | `C = w(13)` ("cheddar", 5,311 s): tela B até 5,311 s; rótulo e "Cheddar" entram juntos em #160. | animador |
| 3 | 9,200–9,333 s (#276–#280) | 5 frames sem conteúdo central (4 vazios + rótulo a 50%). | Quadros vazios (R1 item 5) | Ficha até #281 (9,367 s), rótulo e "75" juntos em #281. | animador |
| 4 | 5,100 s e 9,300 s | Rótulos entram antes da voz: −34 ms ("É") e −46 ms ("Setenta"). Causa: `render.py` linha 8, `w(k) - .05`. | Sincronia (R1 item 9) | Resolvido pelos itens 2 e 3 (rótulo com o 1º elemento da tela). | animador |
| 5 | 5,333–9,267 s | Ficha em y 600–1089; y 1090–1540 vazio (450 px) por 3,9 s. | Espaçamento (R1 item 10) | Passo da ficha de 140 para 200 px (`y += 200`, linhas em 570/770/970/1170), mantendo 72 px. | animador |
| 6 | legenda.md, linha 1 | "Grillato Tropical, R$ 26,90." sem canal. | Regra 4 + aprendizado 29/12 (no Tropical é defeito) | "Grillato Tropical, R$ 26,90 no Anota Aí e no WhatsApp." | social-midia |
| 7 | 3,200 s (#96) | O resumo do topo salta de 0 para 83% em 1 frame (corte seco). | Transições | Ver "Resumo do topo em corte seco" acima. | animador |
