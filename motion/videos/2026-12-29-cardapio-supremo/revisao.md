# Revisão: Você não conta burger, você conta mensagem, com fecho no Supremo Duplo (ângulo 8)

Skills usadas: `revisao-frame-a-frame` e `checagem-de-fatos` (revisor). Nada publicado.

## Rodada 1 — grillato_cardapio_supremo_v2.mp4
Veredito: **REPROVADO** (8 itens)

### Medições
- **Técnico (ffprobe):** 1080x1920, 30/1 fps, H.264 High yuv420p, AAC 44,1 kHz (~178 kb/s), 17,23 s, 517 frames, faststart. OK.
- **MP4 x render.py:** os frames-chave diferem só pelo grão (2,2–2,4). Os tempos abaixo valem para o vídeo.
- **Frames:** os 517 frames foram varridos por script. Pranchas vistas: grade de 0,5 s e #365–380, mais um recorte em 11,9 s com a medição das faixas de texto da tela C (vãos de 23, 45, 132, 70 e 72 px, todos legíveis).
- **Margem:** x 96–983 e y 244–1585. OK.
- **Laranja:** tela A: preço. Tela C: "PRONTO.". Tela D: "R$ 42,90" (preço) + fio do CTA, o que é permitido (1 além do preço). OK.
- **Texto × voz:** GRILLATO +33 ms · SUPREMO +15 · DUPLO +6 · **R$ 42,90 −825 (contra "noventa.", 2,758 s)** · Pedir não precisa de +6 (contra "de") · 20 +28 · mensagens. +8 · No link da bio, +15 · o pedido sai +9 · PRONTO. +10 · 1 · Escolhe +1 · 2 · Confirma +6 · 3 · Volta +1 · 10% de cashback +6 (contra "cashback.") · Delivery em Arapongas. +5 · SUPREMO (fecho) +32 · DUPLO / R$ 42,90 (fecho) +23 · Pelo +26 · link +15 · da +28 · bio +29. Fora o preço inicial, nenhum texto entra antes da voz.
- **Gancho:** produto em 0,033 s e preço em 1,933 s. OK.
- **Pausa antes do preço:** `silencedetect` (−35 dB) em `voz_final.wav` mede 1,417 → 1,917 s = **0,500 s** (−30 dB: 0,501 s; −40 dB: 0,494 s). OK. A música na pausa fica em −34,5 dBFS.
- **Efeitos sonoros:** 1,935 s (preço +18 ms; preço opaco em 1,933 s), 7,608 s (virada +18 ms; "PRONTO." opaco em 7,600 s) e 14,353 s (CTA +18 ms). Nenhum outro transiente. Ver item 5.
- **Fonte:** só Inter. Sem gradiente e sem pílula. OK.

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Grillato Supremo Duplo R$ 42,90, sem descrever ingredientes | voz 0–3,3 s e 14,3 s; telas A e D; legenda | Tabela: Supremo Duplo R$ 42,90 (ingredientes não informados): não descrito. OK | — |
| 2 | Pedido pelo link da bio; 10% de cashback | voz 5,8–11,9 s; tela C; legenda ("cardápio do Anota Aí") | Canais: Anota Aí (link da bio); Cashback 10% no Anota Aí | — |
| 3 | Delivery em Arapongas | voz 12,5–14 s; tela D; legenda | Marca | — |
| 4 | "Pedir não precisa de **20** mensagens" | voz 3,5–5,5 s; tela B; legenda linha 1 | **DEFEITO**: o número 20 não consta no CONTEXTO. Na tela, ele aparece em 330 px como se fosse dado real (regras 3 e 8, "número real da Grillato") | item 6 |
| 5 | Armadilhas: cortesia, Classic Bacon, regra 9, iFood/Keeta, desconto, frete, prazo, horário | vídeo + legenda | Nenhuma ocorrência | — |
| 6 | Teste do genérico | — | Passa: Supremo Duplo R$ 42,90, cashback do link, Arapongas | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 1,933 s (#58) | "R$ 42,90" entra em "quarenta" (1,873 s), 825 ms antes de "noventa." (2,758 s). | Sincronia | Pop em 2,758 s, ou "R$ 42" em "dois" (2,437 s) e ",90" em "noventa". Voz-som: encurtar "Duplo..." para o preço fechar perto de 2,2 s. | voz-som + animador |
| 2 | 3,37–4,47 s (#101–#134) | Quadro vazio de 34 frames (1,1 s): só o resumo do topo, enquanto a voz diz "Pedir não precisa" (3,499–4,46 s). | Quadros vazios / BRIEF estilo 3 | Montar a linha palavra a palavra: "Pedir" em 3,499 s, "não" em 3,919 s, "precisa" em 4,063 s e "de" em 4,461 s. A saída de A termina em 3,499 s. | animador |
| 3 | 5,67–6,43 s (#170–#193) | Quadro vazio de 24 frames (0,8 s): a tela B sai em 5,58–5,76 s e "No link da bio," só entra em 6,433 s, enquanto a voz diz "No link da" (5,809–6,40 s). | Quadros vazios | Manter a tela B até 5,809 s e montar "No link da bio," palavra a palavra a partir de `w(14)` = 5,809 s. | animador |
| 4 | 12,40–13,40 s (#372–#402) | Quadro vazio de 31 frames (1,0 s): só o rótulo de 40 px, que aparece 100% opaco de um frame para o outro em 12,500 s. "Delivery em Arapongas." só entra em 13,400 s, e "Delivery" é dito em 12,532 s. | Quadros vazios / BRIEF estilo 3 | Manter a ficha da tela C até 12,53 s. Fazer o rótulo entrar com fade de 0,18 s e "Delivery em Arapongas." palavra a palavra: "Delivery" em 12,532 s, "em" em 13,218 s e "Arapongas." em 13,395 s. | animador |
| 5 | 14,353 s | O efeito do CTA cai no 1º frame de "SUPREMO" (46% de opacidade em #431), que só passa de 90% em cerca de 14,43 s (80 ms depois). O "R$ 42,90" do fecho entra em 14,900 s, sem som. | BRIEF estilo 5 + aprendizado 29/12 (opacidade no frame do efeito) | "SUPREMO" do fecho em pop opaco em `w(35)` = 14,335 s (o mesmo `pop_esq` do preço), ou mover a marca do CTA para o pop do R$ 42,90 (`--cta 36`). | animador + voz-som |
| 6 | 3,5–5,7 s + legenda | "20 mensagens" é um número que não está no CONTEXTO, apresentado em 330 px como dado. | Regras 3 e 8 / `checagem-de-fatos` | Tirar o número: "Pedir não precisa de vai e vem de mensagem" (voz, tela e legenda), ou o Diretor confirma com o Rodrigo uma contagem real. | Diretor + roteirista + voz-som |
| 7 | 0,000 s (#0) | O 1º frame tem só o cabeçalho e o rodapé, porque "GRILLATO" entra em #1. | Gancho / capa | "GRILLATO" opaco no frame #0. | animador |
| 8 | — | Falta `cenas.md`. | BRIEF (pasta de trabalho) | Entregar `cenas.md`. | designer-cenas |

## Rodada 2 — grillato_cardapio_supremo_v3.mp4
Veredito: **REPROVADO** (4 itens). Decisões (a), (b) e (c) do Diretor aplicadas, conforme o `BRIEF.md`.

### Medições
- **Técnico:** 1080x1920, 30 fps, H.264 High yuv420p, AAC 44,1 kHz, 17,23 s, 517 frames, faststart. OK.
- **MP4 × render.py:** 13 frames-chave em seco: diferença média 2,24–2,35 (só grão). OK.
- **Frames:** 517 varridos; prancha vista com 22 frames (capa, #129–#140, #186–#193, #397–#401, fecho).
- **Margem:** x 96–983, y 244–1585. OK.
- **Laranja:** 1 bloco por tela (preço #58–#127, "PRONTO." #228–#395, R$ 42,90 do fecho #447–#516). OK.
- **Texto × voz:** GRILLATO #0 · SUPREMO +15 · DUPLO +6 · R$ 42,90 +60 contra "quarenta" no `tempos.json`, +16 contra o fim do silêncio (1,917 s): OK · Pedir não precisa de +6 ("de") · 20 +28 (exceção a) · mensagens. +8 · No link da bio, +15 · o pedido sai +9 · PRONTO. +10 · 1 · Escolhe +1 · 2 · Confirma +6 · 3 · Volta +1 · 10% de cashback +6 ("cashback.") · Delivery em Arapongas. +5 · SUPREMO (fecho) 100% em #431, +32 · DUPLO e R$ 42,90 100% em #447, +23 · Pelo +26 · link +15 · da +28 · bio +29. OK.
- **Pausa:** 0,500 s a −35 dB (0,501 / 0,494). OK. **Efeitos:** 1,935 s, 7,609 s ("PRONTO." opaco em 7,600 s) e 14,354 s ("SUPREMO" opaco em 14,367 s). OK.

**Causa comum dos quadros vazios (os 5 vídeos):** no `render.py`, as trocas são `w(k) - .05` e a `saida()` da tela anterior termina nesse instante, mas o elemento novo só aparece no frame seguinte à palavra (ou mais tarde). Resultado: 3 a 5 frames sem texto central em cada troca. Correção pedida (vale para todos): a saída da tela anterior termina **no 1º frame visível do elemento novo** (ex.: `B = ceil(w(k)*30)/30`, saída de 0,10 s terminando em B, ou corte seco nesse frame). Critério de aceite: no máximo 1 frame com a faixa y 470–1400 abaixo de 3.000 px claros (lum > 60).
**Resumo do topo em corte seco (os 5 vídeos):** o resumo usa `c.ap(B - .1, .24)` dentro do `else`, então só é desenhado a partir de B e salta de 0 para 83–88% de opacidade em 1 frame. Correção: desenhar o resumo fora do `if t < B` a partir de `B - .1` (não colide com a tela A: resumo até y 449, tela A a partir de y 465), ou usar `c.ap(B, .18)`.

### Conferência da rodada 1
| # R1 | Situação | Medida na v3 |
|---|---|---|
| 1 | OK | Exceção (a) |
| 2 | **PARCIAL** | A tela A agora fica até 4,41 s; restam 5 frames vazios em #130–#134 (4,333–4,467 s). Eram 34 |
| 3 | **PARCIAL** | #188–#192 (6,267–6,400 s): 5 frames vazios. Eram 24 |
| 4 | **PARCIAL** | #398–#400 (13,267–13,333 s): 3 frames vazios. Em #401 o resumo some e o rótulo de 40 px aparece a 100% no mesmo frame (o fade de 0,18 s pedido não foi feito) |
| 5 | OK | SUPREMO opaco em #431; efeito em 14,354 s |
| 6 | Decisão (c) | "20 mensagens" vai para a lista de aprovação do Rodrigo |
| 7 | OK | GRILLATO 100% no #0 |
| 8 | OK | `cenas.md` entregue |

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Grillato Supremo Duplo R$ 42,90 (sem ingredientes) | telas A e D, resumo, legenda | Tabela | — |
| 2 | Link da bio: escolhe, confirma, 10% de cashback | tela C, legenda | Ângulo 8 + Cashback (Anota Aí = link da bio) | — |
| 3 | "20 mensagens" | tela B, legenda | Decisão (c): figura de linguagem, pendente do sim do Rodrigo | Diretor |
| 4 | Delivery em Arapongas | tela D, legenda | Marca | — |
| 5 | Armadilhas e teste do genérico | vídeo + legenda | Nenhuma; passa | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 4,333–4,467 s (#130–#134) | 5 frames vazios antes de "Pedir não precisa de" (visível de fato em #135). | Quadros vazios (R1 item 2) | Saída de A terminando em #135; ver causa comum. | animador |
| 2 | 6,267–6,400 s (#188–#192) | 5 frames vazios antes de "No link da bio," (#193). | Quadros vazios (R1 item 3) | Tela B até #193. | animador |
| 3 | 13,267–13,367 s (#398–#401) | 3 frames vazios; em #401 o resumo do topo some e o rótulo aparece a 100% de um frame para o outro (corte seco). | Quadros vazios + transições (R1 item 4) | Tela C até #402 (13,400 s); rótulo com `c.ap(D, .18)`; resumo com saída de 0,18 s. | animador |
| 4 | 4,433 s (#133) | Resumo do topo salta de 0 para 88% em 1 frame. | Transições | Ver "Resumo do topo em corte seco". | animador |
