# Revisão: Combo pra 2, lanche da virada / Faz a conta (ângulo 3)

Skills usadas: `revisao-frame-a-frame` e `checagem-de-fatos` (revisor). Nada publicado.

## Rodada 1 — grillato_combo_virada_v2.mp4
Veredito: **REPROVADO** (10 itens)

### Medições
- **Técnico (ffprobe):** 1080x1920, 30/1 fps, H.264 High yuv420p, AAC 44,1 kHz (~182 kb/s), 16,87 s, 506 frames, faststart. OK.
- **MP4 x render.py:** os frames-chave diferem só pelo grão (2,2–2,4). Os tempos abaixo valem para o vídeo.
- **Frames:** os 506 frames foram varridos por script. Pranchas vistas: grade de 0,5 s, #122–137 e #280–295, mais recortes em 9,3 s e 15,9 s.
- **Margem:** x 96–991 e y 244–1585. Cumpre 80–1000 / 200–1620. O pop de "R$ 7,29" chega a x 991 (ver item 7).
- **Laranja:** nenhum frame com 2 elementos laranja. Tela A: preço. Tela B: "R$ 7,29". Tela C: só o fio do CTA. OK.
- **Texto × voz:** COMBO +33 ms · GRILLATO +25 · PRA 2 +28 · **R$ 72,90 −965 (contra "noventa,", 3,032 s)** · pra fechar o ano. +29 · Faz a conta: 0 · pedindo pelo Anota Aí +27 · ou pelo WhatsApp, +10 · voltam +13 · **R$ 7,29 −637 (contra "nove", 8,637 s)** · de cashback. +31 · A gente abre +13 · Terça +3 · Quarta +16 · 29/12 +33 · 30/12 +2 · 18h30–22h +23 (contra "duas.") · Pede +14 · pelo +27 · link +27 · da +29 · bio +29.
- **Gancho:** produto em 0,033 s e preço em 2,067 s. OK, no limite.
- **Pausa antes do preço:** `silencedetect` (−35 dB) em `voz_final.wav` mede 1,563 → 2,063 s = **0,500 s** (−30 dB: 0,522 s; −40 dB: 0,488 s). OK. A música na pausa fica em −32,5 dBFS.
- **Efeitos sonoros:** 2,081 s (preço +18 ms), 8,003 s (virada +18 ms; "R$ 7,29" já está opaco em 8,000 s) e 14,671 s (CTA +18 ms). Nenhum outro transiente. OK.
- **Fonte:** só Inter. Sem gradiente e sem pílula. OK.

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Combo Grillato pra 2 R$ 72,90 | voz 0–3,4 s; tela A; topo; legenda | Tabela | — |
| 2 | 10% = R$ 7,29 de cashback pelo Anota Aí ou pelo WhatsApp | voz 4,5–9,4 s; tela B; rótulo da tela C; legenda | Cashback: 10% no Anota Aí e no WhatsApp; ângulo 3 (R$ 7,29). A conta confere: 0,10 × 72,90 = 7,29 | — |
| 3 | Abre terça 29/12 e quarta 30/12, 18h30–22h | voz 9,6–14,4 s; tela C; legenda | Semana de 28/12: aberto na segunda 28, na terça 29 e na quarta 30, 18h30–22h. No calendário de 2026, 29/12 é terça e 30/12 é quarta | — |
| 4 | Nada sobre 31/12, 01/01 ou 02/01 | vídeo + legenda | Conferido: nenhuma ocorrência. "Pra fechar o ano" / "Pra fechar 2026" não afirma abertura nem fechamento em 31/12 | — |
| 5 | Armadilhas: cortesia, Classic Bacon, regra 9, cashback com iFood/Keeta, desconto, frete, prazo, "custo zero" | vídeo + legenda | Nenhuma ocorrência | — |
| 6 | Teste do genérico | — | Passa: R$ 72,90 → R$ 7,29, as datas reais e "Delivery em Arapongas" na legenda. No vídeo, Arapongas aparece só no rodapé fixo (ver item 9) | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 4,433 s ao fim (#133–#505) | **Texto sobreposto no resumo do topo:** "COMBO GRILLATO PRA 2" (Black 56, x 96–783) e "R$ 72,90" (ExtraBold 56, a partir de x 734). São 49 px de sobreposição ("PRAR$"). | Legibilidade | Os dois em 44 px (título até x 636, preço a partir de x 788), ou o preço numa 2ª linha em y 446. | animador |
| 2 | 2,067 s (#62) | "R$ 72,90" entra em "setenta" (2,058 s), 965 ms antes de "noventa," (3,032 s). | Sincronia | Pop em 3,032 s, ou "R$ 72" em "dois" (2,722 s) e ",90" em "noventa". Voz-som: encurtar "dois..." para o preço fechar perto de 2,3 s. | voz-som + animador |
| 3 | 8,000 s (#240) | "R$ 7,29" entra em "sete" (7,985 s), 637 ms antes de "nove" (8,637 s). | Sincronia | Pop em 8,637 s, e o pipeline com `--virada 28` para o efeito acompanhar. Ou "R$ 7" em "sete" e ",29" em "nove". | animador + voz-som |
| 4 | 4,13–4,40 s (#124–#132) | "pra fechar o ano." (72 px, cinza) fica só 270 ms na tela, e 100% opaco só em #125–#127 (100 ms), porque a tela A sai em 4,23–4,41 s. Não dá para ler. | Legibilidade | Manter a tela A até `w(15)` = 4,833 s (saída em 4,65–4,83 s), ou levar "pra fechar o ano." para o resumo do topo. Mínimo de 0,6 s a 100%. | animador |
| 5 | 4,30–4,83 s (#129–#144) | Quadro vazio: 16 frames (530 ms) com só o resumo do topo. "Faz" é dito em 4,458 s, mas "Faz a conta:" só aparece em 4,833 s. | Quadros vazios | Resolvido junto com o item 4: a saída de A termina em 4,833 s, exatamente quando "Faz a conta:" entra. No máximo 1 frame sem texto central. | animador |
| 6 | 9,50–9,60 s (#285–#288) | 4 frames quase vazios entre a tela B e a tela C (o rótulo de 36 px entra em 9,600 s e "A gente abre", em 10,033 s). | Quadros vazios | Saída de B em 9,45–9,63 s cruzando com o rótulo, e "A gente abre" em `w(33)`. Hoje "A" (9,633 s) e "gente" já têm voz, sem texto. | animador |
| 7 | 7,98–8,20 s | O pop de "R$ 7,29" (Black 220, escala 1,14) chega a x 991. Cabe no limite de 1000, mas sai da área útil do BRIEF (984). O tamanho final já vai até x 909. | BRIEF (área útil x 96–984) + aprendizado 20/12 | Black 220 → 200 px (final até x 835; com o pop, até cerca de 939). | animador |
| 8 | 14,10 s ao fim (#423–#505) | Na linha "Quarta  30/12  18h30–22h", "30/12" termina em x 578 e "18h30–22h" começa em x 588: vão de 10 px, que se lê "30/1218h30". | Legibilidade / espaçamento | Linhas de data em ExtraBold 64 (Quarta 30/12 até x 524, horário a partir de x 632: vão de 108 px), ou o horário numa linha própria abaixo das duas datas: "das 18h30 às 22h". | animador |
| 9 | 0,000 s (#0) | O 1º frame tem só o cabeçalho e o rodapé, porque "COMBO" entra em #1. | Gancho / capa | "COMBO" opaco no frame #0. | animador |
| 10 | — | Falta `cenas.md`. | BRIEF (pasta de trabalho) | Entregar `cenas.md`. | designer-cenas |

## Rodada 2 — grillato_combo_virada_v3.mp4
Veredito: **REPROVADO** (6 itens). Decisões (a), (b) e (c) do Diretor aplicadas, conforme o `BRIEF.md`.

### Medições
- **Técnico:** 1080x1920, 30 fps, H.264 High yuv420p, AAC 44,1 kHz, 16,87 s, 506 frames, faststart. OK.
- **MP4 × render.py:** 13 frames-chave em seco: diferença média 2,26–2,42 (só grão). OK.
- **Frames:** 506 varridos; prancha vista com 26 frames (capa, #124–#150, #228–#302, datas, CTA).
- **Margem:** x 96–991 e y 244–1585. Limite 80/1000 cumprido; **área útil do BRIEF (984) estourada em #240** (pop do R$ 7,29 até x 991 no MP4, 1000 no código).
- **Resumo do topo:** 46 px; título x 96–660, preço x 779–984: vão de 119 px. OK.
- **Datas:** 60 px. "30/12" termina em x 498 e "18h30–22h" começa em x 654: vão de 156 px. OK. Mas "29/12" começa em x 289 e "30/12" em x 328 (coluna desalinhada em 39 px).
- **Laranja:** 1 bloco por tela (preço #62–#139, R$ 7,29 #240–#294); sublinhado branco. OK.
- **Texto × voz:** COMBO #0 · GRILLATO +25 · PRA 2 +28 · R$ 72,90 +9 (exceção a) · pra fechar o ano. +29 · Faz a conta: +34 (1º frame com opacidade acima de 1% em 4,867 s; limite de 1 frame) · pedindo pelo Anota Aí +27 · ou pelo WhatsApp, +10 · voltam +13 · R$ 7,29 +15 contra "sete" (exceção a) · de cashback. +31 · rótulo C −20 contra "abre" (resumo do que já foi dito) · A gente abre +13 · Terça +3 · Quarta +16 · 29/12 +33 ("nove") · 30/12 +2 · 18h30–22h +23 · Pede +14 · pelo +27 · link +27 · da +29 · bio +29. OK.
- **Pausa:** 0,500 s a −35 dB (0,522 / 0,488). OK. **Efeitos:** 2,081 s, 8,004 s (R$ 7,29 opaco em 8,000 s) e 14,672 s. OK.

**Causa comum dos quadros vazios (os 5 vídeos):** no `render.py`, as trocas são `w(k) - .05` e a `saida()` da tela anterior termina nesse instante, mas o elemento novo só aparece no frame seguinte à palavra (ou mais tarde). Resultado: 3 a 5 frames sem texto central em cada troca. Correção pedida (vale para todos): a saída da tela anterior termina **no 1º frame visível do elemento novo** (ex.: `B = ceil(w(k)*30)/30`, saída de 0,10 s terminando em B, ou corte seco nesse frame). Critério de aceite: no máximo 1 frame com a faixa y 470–1400 abaixo de 3.000 px claros (lum > 60).
**Resumo do topo em corte seco (os 5 vídeos):** o resumo usa `c.ap(B - .1, .24)` dentro do `else`, então só é desenhado a partir de B e salta de 0 para 83–88% de opacidade em 1 frame. Correção: desenhar o resumo fora do `if t < B` a partir de `B - .1` (não colide com a tela A: resumo até y 449, tela A a partir de y 465), ou usar `c.ap(B, .18)`.

### Conferência da rodada 1
| # R1 | Situação | Medida na v3 |
|---|---|---|
| 1 | OK | 46 px, vão de 119 px |
| 2 | OK | Exceção (a): 2,067 s contra "setenta" 2,058 s |
| 3 | OK | Exceção (a): 8,000 s contra "sete" 7,985 s; efeito 8,004 s |
| 4 | **NÃO CORRIGIDO** | "pra fechar o ano." fica a ≥ 95% só de 4,218 a 4,606 s (12 frames, 0,40 s). Pedido: mínimo 0,6 s |
| 5 | **PARCIAL** | #141–#145 (4,700–4,833 s): 5 frames sem texto central (eram 16) |
| 6 | **PARCIAL** | #297–#299 (9,900–9,967 s) vazios e #300 só com o rótulo de 36 px: 4 frames |
| 7 | **NÃO CORRIGIDO** | R$ 7,29 continua Black 220; o pop vai até x 991 (MP4) / 1000 (código) em #240 |
| 8 | OK | Vão de 156 px entre data e horário |
| 9 | OK | COMBO 100% no #0 |
| 10 | OK | `cenas.md` entregue |

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Combo Grillato pra 2 R$ 72,90 | tela A, resumo, legenda | Tabela | — |
| 2 | R$ 7,29 de cashback no Anota Aí e WhatsApp (10% de 72,90 = 7,29) | tela B, rótulo C, legenda | Cashback 10% + ângulo 3 | — |
| 3 | Abre terça 29/12 e quarta 30/12, 18h30–22h | tela C, legenda | Semana de 28/12; calendário: 29/12/2026 é terça, 30/12 é quarta. Sem 31/12, 01/01, 02/01 | — |
| 4 | Armadilhas e teste do genérico | vídeo + legenda | Nenhuma; passa | — |
| Obs. | "A gente abre terça e quarta" só vale se publicado até 29/12 (hoje). | — | Não é defeito da peça: vai na lista de aprovação com a data-limite de publicação | Diretor |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 4,133–4,767 s | "pra fechar o ano." a ≥ 95% por só 0,40 s. | Legibilidade (R1 item 4) | `B = w(15)` e saída terminando no 1º frame de "Faz a conta:" (#146): dá 4,218–4,833 s ≈ 0,6 s. Se não chegar a 0,6 s, levar "pra fechar o ano." para o resumo do topo. | animador |
| 2 | 4,700–4,833 s (#141–#145) | 5 frames sem texto central. | Quadros vazios (R1 item 5) | Ver causa comum; máx. 1 frame. | animador |
| 3 | 9,900–10,000 s (#297–#300) | 4 frames sem conteúdo central antes de "A gente abre" (#301). | Quadros vazios (R1 item 6) | Tela B até #301; rótulo e "A gente abre" juntos em #301. | animador |
| 4 | 8,000–8,200 s (#240–#245) | Pop do "R$ 7,29" (Black 220) chega a x 991 no MP4 / 1000 no código; área útil termina em 984. | BRIEF área útil (R1 item 7) | Black 220 → 200 px (final até x 835; com o pop, cerca de 939). | animador |
| 5 | 10,233 s ao fim (#307–#505) | Coluna das datas desalinhada: "29/12" em x 289, "30/12" em x 328 (39 px), porque cada data segue o nome do dia. | Alinhamento de ficha | Data em x fixo nas duas linhas: `X0 + f.getlength("Quarta  ")` (x 328). | animador |
| 6 | 4,800 s (#144) | Resumo do topo salta de 0 para 86% em 1 frame. | Transições | Ver "Resumo do topo em corte seco". | animador |
