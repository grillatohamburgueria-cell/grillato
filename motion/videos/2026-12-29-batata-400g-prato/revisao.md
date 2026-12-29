# Revisão: 400g não é acompanhamento, é prato (ângulo 7)

Skills usadas: `revisao-frame-a-frame` e `checagem-de-fatos` (revisor). Nada publicado.

## Rodada 1 — grillato_batata_400g_prato_v2.mp4
Veredito: **REPROVADO** (14 itens)

### Medições
- **Técnico (ffprobe):** 1080x1920, 30/1 fps, H.264 High yuv420p, AAC 44,1 kHz (~181 kb/s), 14,23 s, 427 frames, faststart. OK.
- **MP4 x render.py:** os frames-chave diferem só pelo grão (2,2–2,4). Os tempos abaixo valem para o vídeo.
- **Frames:** os 427 frames foram varridos por script. Pranchas vistas: grade de 0,5 s e #190–205, mais recortes em resolução cheia em 6,1 s (tela B) e 13,8 s (tela C).
- **Margem:** x 96–982 e y 244–1585. OK.
- **Laranja:** 2 elementos em 5,80–6,33 s (fio que risca "acompanhamento…" em y 1000–1007 + "É PRATO.") e em 13,03–14,20 s ("10%" + fio do CTA).
- **Texto × voz:** BATATA +33 ms · EXTRA +24 · CROCANTE +16 · **R$ 29,90 −872 (contra "noventa.", 2,739 s)** · **400g −590 (contra "gramas.", 3,923 s)** · Isso não é +15 · acompanhamento… +26 · **É PRATO. −168 (contra "prato.", 5,968 s)** · "400g · é prato" (resumo) · Aqui em Arapongas, +25 · pedindo pelo +20 · Anota Aí +12 · WhatsApp +4 · **ainda volta −313 (contra "volta", 10,380 s)** · **10% −311 (contra "cento", 11,011 s)** · de cashback +25 · Pede +28 · pelo +30 · link +20 · da +32 · bio 0.
- **Gancho:** produto em 0,033 s e preço em 1,867 s. OK.
- **Pausa antes do preço:** `silencedetect` (−35 dB) em `voz_final.wav` mede 1,317 → 1,844 s = **0,528 s** (−30 dB: 0,541 s; −40 dB: 0,515 s). Está dentro de 0,50 ± 0,05. A música na pausa fica em −32,9 dBFS.
- **Efeitos sonoros:** 1,862 s (preço +18 ms), 5,810 s (virada +18 ms) e 12,023 s (CTA +18 ms). Nenhum outro transiente. OK quanto às marcas (ver item 3).
- **Fonte:** só Inter. Sem gradiente e sem pílula. OK.

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Batata Extra Crocante 400g, R$ 29,90 | voz 0–3,9 s; telas A e B; topo; legenda | Tabela: Batata Extra Crocante 400g R$ 29,90 | — |
| 2 | "Não é acompanhamento, é prato" | voz 4,4–6,3 s; tela B; legenda | Ângulo 7 | — |
| 3 | Arapongas; 10% de cashback pelo Anota Aí ou pelo WhatsApp | voz 6,6–11,7 s; tela C; legenda | Marca; Cashback 10% no Anota Aí e no WhatsApp | — |
| 4 | R$ 29,90 sem canal (o canal aparece só ligado ao cashback), no vídeo e na legenda | 1,87 s ao fim; legenda linha 1 | Regra 4, o mesmo caso da Batata Extra Crocante (29/12). **DEFEITO leve** | item 12 |
| 5 | Armadilhas: cortesia de batata/molho/chocolate, Classic Bacon, regra 9, iFood/Keeta, desconto, frete, prazo, horário | vídeo + legenda | Nenhuma ocorrência | — |
| 6 | Teste do genérico | — | Passa: 400g, R$ 29,90, Arapongas na tela e na voz, 10% só nos canais diretos | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 1,867 s (#56) | "R$ 29,90" entra em "vinte" (1,877 s), 872 ms antes de "noventa." (2,739 s). | Sincronia | Pop em 2,739 s, ou "R$ 29" em "nove" (2,319 s) e ",90" em "noventa". Voz-som: encurtar o gancho para o preço fechar perto de 2,2 s. | voz-som + animador |
| 2 | 3,333 s (#100) | "400g" entra em "Quatrocentos" (3,303 s), 590 ms antes de "gramas." (3,923 s). | Sincronia | Entrada de "400g" em 3,923 s, ou "400" em 3,303 s e o "g" em 3,923 s. | animador |
| 3 | 5,800 s (#174) | "É PRATO." entra inteiro em "é" (5,792 s), 168 ms antes de "prato." (5,968 s), e o efeito da virada vai junto. | Sincronia | Pop de "É PRATO." e o risco em 5,968 s, com o pipeline em `--virada 15` (efeito em cerca de 5,986 s). | animador + voz-som |
| 4 | 10,067 s (#302) | "ainda volta" entra 313 ms antes de "volta" (10,380 s). | Sincronia | Entrada em `w(27)` = 10,380 s. | animador |
| 5 | 10,700 s (#321) | "10%" entra em "dez" (10,690 s), 311 ms antes de "cento" (11,011 s). | Sincronia | Pop em `w(30)` = 11,011 s. | animador |
| 6 | 5,80–6,33 s (#174–#189) | Dois laranjas na tela: o fio de 8 px que risca "acompanhamento…" e "É PRATO.". | BRIEF estilo 2 | Fio do risco em branco `#f4ece6` (ou cinza `#a8988c`). Só "É PRATO." fica laranja. | animador |
| 7 | 13,03–14,20 s (#391–#426) | Dois laranjas: "10%" e o fio do CTA. | BRIEF estilo 2 | Fio do CTA em branco (`lib/editorial.py`, `cta()`), ou "10%" volta a branco quando o fio desenha. | animador |
| 8 | 6,43–6,97 s (#193–#209) | Quadro vazio de 17 frames (570 ms): só o resumo e, a partir de 6,53 s, o rótulo de 40 px. "Aqui" é dito em 6,565 s. | Quadros vazios | Manter a tela B até 6,975 s (saída em 6,80–6,975 s), com o rótulo e "Aqui em Arapongas," entrando em `w(18)` = 6,975 s. | animador |
| 9 | 3,17–3,30 s (#95–#99) | 5 frames vazios entre a tela A e o "400g". | Quadros vazios | Cruzar a saída de A com a entrada do "400g" (depois de corrigir o item 2, manter A até 3,92 s). No máximo 1 frame vazio. | animador |
| 10 | 11,37 s ao fim (#341–#426) | "de cashback" não se alinha com "10%": medido no frame, a base de "de cashback" fica em y 1266 e a de "10%" em y 1305, 39 px acima. | Alinhamento (aprendizado 29/12) | "de cashback" de y 1196 para 1235. | animador |
| 11 | 3,33–6,50 s | "400g" (Black 300) termina em y 826, e "Isso não é" começa em y 856. São 30 px sob um título de 300 px, e o "g" quase encosta no texto de baixo. | Espaçamento | Descer "Isso não é" (840 → 870), "acompanhamento…" (940 → 970) e "É PRATO." (1100 → 1130). "É PRATO." termina em y 1293. | animador |
| 12 | 1,87 s ao fim + legenda | R$ 29,90 sem canal. Anota Aí e WhatsApp aparecem só ligados ao cashback. | Regra 4 (defeito leve, mesmo caso da revisão de 29/12) | Legenda: "R$ 29,90 no Anota Aí e no WhatsApp". No vídeo, o rótulo da tela C passa a "400g · R$ 29,90 no Anota Aí e WhatsApp" (Bold 36), entrando depois de "WhatsApp" (9,363 s). | Diretor (decide) + social-midia + animador |
| 13 | 0,000 s (#0) | O 1º frame tem só o cabeçalho e o rodapé, porque "BATATA" entra em #1. | Gancho / capa | "BATATA" opaco no frame #0. | animador |
| 14 | — | Falta `cenas.md`. | BRIEF (pasta de trabalho) | Entregar `cenas.md`. | designer-cenas |

## Rodada 2 — grillato_batata_400g_prato_v3.mp4
Veredito: **REPROVADO** (5 itens). Decisões (a), (b) e (c) do Diretor aplicadas, conforme o `BRIEF.md`.

### Medições
- **Técnico:** 1080x1920, 30 fps, H.264 High yuv420p, AAC 44,1 kHz, 14,23 s, 427 frames, faststart. OK.
- **MP4 × render.py:** 9 frames-chave em seco: diferença média 2,20–2,35 (só grão). OK. Áudio refeito (virada em "prato.").
- **Frames:** 427 varridos; prancha vista com 21 frames (capa, #94–#100, virada #179–#210, fecho).
- **Margem:** x 96–982, y 244–1585. OK.
- **Laranja:** 1 bloco por tela (preço #56–#93, "É PRATO." #180–#203, "10%" #321–#426); risco e sublinhado brancos. OK.
- **Base:** "10%" termina em y 1306 e "de cashback" em y 1305 (1 px). OK.
- **Espaço:** "400g" termina em y 825 e "Isso não é" começa em y 856: 31 px.
- **Texto × voz:** BATATA #0 · EXTRA +24 · CROCANTE +16 · R$ 29,90 −10 contra "vinte" (exceção a) · 400g +30 contra "Quatrocentos" (exceção a) · Isso não é +15 · acompanhamento… +26 · É PRATO. +32 ("prato.") · rótulo C −42 contra "Arapongas" (resumo do que já foi dito) · Aqui em Arapongas, +25 · pedindo pelo +20 · Anota Aí +12 · WhatsApp +4 · ainda volta +20 · 10% +10 (exceção a) · de cashback +25 · Pede +28 · pelo +30 · link +20 · da +32 · bio 0. OK.
- **Pausa:** 0,528 s a −35 dB (0,541 / 0,515): dentro de 0,50 ± 0,05. OK. **Efeitos:** 1,862 s, 5,987 s ("É PRATO." opaco em 6,000 s) e 12,024 s. OK.

**Causa comum dos quadros vazios (os 5 vídeos):** no `render.py`, as trocas são `w(k) - .05` e a `saida()` da tela anterior termina nesse instante, mas o elemento novo só aparece no frame seguinte à palavra (ou mais tarde). Resultado: 3 a 5 frames sem texto central em cada troca. Correção pedida (vale para todos): a saída da tela anterior termina **no 1º frame visível do elemento novo** (ex.: `B = ceil(w(k)*30)/30`, saída de 0,10 s terminando em B, ou corte seco nesse frame). Critério de aceite: no máximo 1 frame com a faixa y 470–1400 abaixo de 3.000 px claros (lum > 60).
**Resumo do topo em corte seco (os 5 vídeos):** o resumo usa `c.ap(B - .1, .24)` dentro do `else`, então só é desenhado a partir de B e salta de 0 para 83–88% de opacidade em 1 frame. Correção: desenhar o resumo fora do `if t < B` a partir de `B - .1` (não colide com a tela A: resumo até y 449, tela A a partir de y 465), ou usar `c.ap(B, .18)`.

### Conferência da rodada 1
| # R1 | Situação | Medida na v3 |
|---|---|---|
| 1 | OK | Exceção (a) |
| 2 | OK | Exceção (a) |
| 3 | OK | "É PRATO." e risco em 6,000 s; efeito em 5,987 s |
| 4 | OK | "ainda volta" +20 ms contra "volta" |
| 5 | OK | Exceção (a) |
| 6 | OK | Risco branco |
| 7 | OK | Sublinhado branco |
| 8 | **PARCIAL** | #206–#209 (6,867–6,967 s): 4 frames vazios (eram 17) |
| 9 | **NÃO CORRIGIDO** | #95–#99 (3,167–3,300 s): 5 frames vazios, igual à R1 |
| 10 | OK | Base com 1 px de diferença |
| 11 | **NÃO CORRIGIDO** | 31 px entre "400g" e "Isso não é" ("Isso não é" continua em y 840) |
| 12 | OK no vídeo (decisão b); **legenda não corrigida** | Legenda: "por R$ 29,90." sem canal |
| 13 | OK | BATATA 100% no #0 |
| 14 | OK | `cenas.md` entregue |

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Batata Extra Crocante 400g R$ 29,90 | telas A e B, resumo, legenda | Tabela | — |
| 2 | 10% de cashback no Anota Aí e WhatsApp | tela C, legenda | Cashback | — |
| 3 | "É prato", Arapongas, link da bio | voz, tela, legenda | Ângulo 7 / Marca | — |
| 4 | Legenda: "400g de Batata Extra Crocante por R$ 29,90." sem canal | legenda.md, linha 1 | Regra 4. **DEFEITO** (pedido na R1, item 12) | item 4 |
| 5 | Armadilhas e teste do genérico | vídeo + legenda | Nenhuma; passa | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 3,167–3,300 s (#95–#99) | 5 frames vazios antes do "400g" (#100). | Quadros vazios (R1 item 9) | Saída de A terminando em #100 (3,333 s); ver causa comum. | animador |
| 2 | 6,867–6,967 s (#206–#209) | 4 frames vazios antes de "Aqui em Arapongas," (#210). | Quadros vazios (R1 item 8) | Tela B até #210; rótulo e "Aqui em Arapongas," juntos em #210. | animador |
| 3 | 3,333–6,900 s | 31 px entre a base do "400g" (y 825) e "Isso não é" (y 856). | Espaçamento (R1 item 11) | "Isso não é" 840 → 870, "acompanhamento…" 940 → 970, "É PRATO." 1100 → 1130 (termina em y 1283). | animador |
| 4 | legenda.md, linha 1 | Preço sem canal. | Regra 4 (R1 item 12) | "400g de Batata Extra Crocante por R$ 29,90 no Anota Aí e no WhatsApp." | social-midia |
| 5 | 3,267 s (#98) | Resumo do topo salta de 0 para 85% em 1 frame. | Transições | Ver "Resumo do topo em corte seco". | animador |
