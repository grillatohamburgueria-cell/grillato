# Revisão: Escolhe você. Não, escolhe você (ângulo 10)

Skills usadas: `revisao-frame-a-frame` e `checagem-de-fatos` (revisor). Nada publicado.

## Rodada 1 — grillato_escolhe_voce_combo_v2.mp4
Veredito: **REPROVADO** (8 itens)

### Medições
- **Técnico (ffprobe):** 1080x1920, 30/1 fps, H.264 High yuv420p, AAC 44,1 kHz (~180 kb/s), 16,20 s, 486 frames, faststart. OK.
- **MP4 x render.py:** os frames-chave renderizados de novo diferem do MP4 só pelo grão (diferença média de 2,2–2,4). Os tempos abaixo valem para o vídeo.
- **Frames:** os 486 frames foram varridos por script. Pranchas vistas: grade de 0,5 s, #100–115 e #176–191, mais um recorte em resolução cheia do topo em 4,5 s.
- **Margem:** x 96–982 e y 244–1585 em todos os frames. OK.
- **Laranja:** um elemento por tela até 13,77 s. De 13,77 s ao fim, são dois: "Ninguém" (y 500–647) e o fio do CTA (y 1522–1527).
- **Texto × voz:** COMBO +33 ms · GRILLATO +2 · PRA 2 +5 (contra "dois...") · **R$ 72,90 −1081 (contra "noventa.", 2,981 s)** · — Escolhe você. +24 (contra "você.") · — Não, +26 · escolhe você. +8 · Ninguém +22 · precisa escolher: +26 · 2× Da Casa Especial +24 · 400g de batata 0 · 1 Coca +16 · 1 Guaraná +9 · Pede +33 · pelo +24 · link +3 · da +26 · bio +5.
- **Gancho:** produto em 0,033 s e preço em 1,900 s. OK.
- **Pausa antes do preço:** `silencedetect` (−35 dB) em `voz_final.wav` mede 1,394 → 1,894 s = **0,500 s** (−30 dB: 0,515 s; −40 dB: 0,490 s). OK. A música na pausa fica em −34,0 dBFS.
- **Efeitos sonoros:** 1,912 s (preço +18 ms), 6,129 s (virada +18 ms; o "Ninguém" já está 100% opaco em 6,133 s) e 12,852 s (CTA +18 ms). Nenhum outro transiente. OK.
- **Fonte:** só Inter. Sem gradiente e sem pílula. OK.

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Combo Grillato pra 2 R$ 72,90 | voz 0–3,5 s; tela A; topo | Tabela: Combo Grillato pra 2 R$ 72,90 | — |
| 2 | 2 Da Casa Especial, 400g de batata, 1 Coca, 1 Guaraná | voz 7,4–12,6 s; ficha; legenda | Mesma linha (os molhos foram omitidos, o que é permitido) | — |
| 3 | Pede pelo link da bio, Arapongas | voz 12,8–15,2 s; CTA; legenda | Canais / Marca | — |
| 4 | R$ 72,90 sem canal, no vídeo e na legenda | 1,9 s ao fim; legenda linha 3 | Regra 4. **DEFEITO** | item 6 |
| 5 | Armadilhas: cortesia, Classic Bacon, regra 9, iFood/Keeta, desconto, frete, prazo, horário | vídeo + legenda | Nenhuma ocorrência | — |
| 6 | Teste do genérico | — | Passa: R$ 72,90 e a composição real do combo, e Arapongas na voz | — |
| 7 | A nota da `legenda.md` diz "Cashback só ligado ao Anota Aí e ao WhatsApp", mas a legenda não cita cashback | legenda.md, rodapé | A autochecagem não confere com o texto | Corrigir a nota (ou incluir o cashback, ver item 6) |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 3,567 s ao fim (#107–#485) | **Texto sobreposto no resumo do topo:** "COMBO GRILLATO PRA 2" (Black 56) vai de x 96 a 783, e "R$ 72,90" (ExtraBold 56, âncora à direita em 984) começa em x 734. São 49 px de sobreposição, e na tela aparece "PRAR$". | Legibilidade | Baixar os dois para 44 px (título até x 636, preço a partir de x 788: vão de 152 px), ou manter 56 px e levar o preço para uma 2ª linha em y 446, alinhado à esquerda. | animador |
| 2 | 1,900 s (#57) | "R$ 72,90" entra em "setenta" (1,909 s), 1081 ms antes de "noventa." (2,981 s). | Sincronia | Pop em 2,981 s, ou "R$ 72" em "dois" (2,672 s) e ",90" em "noventa". Voz-som: encurtar "dois..." (hoje 1,062–1,394 s) para o preço fechar perto de 2,2 s. Exceção, se houver, só por decisão do Diretor registrada no BRIEF. | voz-som + animador |
| 3 | 3,43–4,07 s (#103–#121) | Quadro vazio de 630 ms: #103–#106 sem nenhum texto central, e #107–#121 só com o resumo. "Escolhe" é dito em 3,590 s, mas a fala só aparece em 4,067 s. | Quadros vazios / BRIEF estilo 3 | Trocar B para `w(9)` = 3,590 s (saída de A em 3,41–3,59 s cruzando com o resumo). Fazer "— Escolhe" entrar em 3,590 s e "você." em 4,043 s, na mesma linha. | animador |
| 4 | 6,03–6,10 s (#181–#183) | 3 frames vazios entre a fala do casal e "Ninguém". | Quadros vazios | Saída da tela B em 5,93–6,11 s, terminando exatamente no pop de "Ninguém" (6,111 s). | animador |
| 5 | 13,77–16,17 s (#413–#485) | Dois laranjas na tela: "Ninguém" e o fio do CTA. | BRIEF estilo 2 | Fio do CTA em branco, ou "Ninguém" volta a branco quando o fio desenha (13,76 s). A mudança vale para `lib/editorial.py` (`cta()`). | animador |
| 6 | 1,9 s ao fim + legenda | R$ 72,90 sem canal, no vídeo e na legenda. | Regra 4 | Narração: "Pede pelo link da bio ou no WhatsApp". Na tela, abaixo do CTA, Bold 36 cinza: "R$ 72,90 no Anota Aí e no WhatsApp", entrando depois de "WhatsApp" na voz. Na legenda: "R$ 72,90 no Anota Aí e no WhatsApp". | Diretor (decide) + roteirista + social-midia + animador |
| 7 | 0,000 s (#0) | O 1º frame tem só o cabeçalho e o rodapé, porque "COMBO" entra em #1. | Gancho / capa | "COMBO" opaco no frame #0 (a palavra começa em 0,000 s). | animador |
| 8 | — | Falta `cenas.md`. | BRIEF (pasta de trabalho) | Entregar `cenas.md`. | designer-cenas |

## Rodada 2 — grillato_escolhe_voce_combo_v3.mp4
Veredito: **REPROVADO** (5 itens). Decisões (a), (b) e (c) do Diretor aplicadas, conforme o `BRIEF.md`.

### Medições
- **Técnico:** 1080x1920, 30 fps, H.264 High yuv420p, AAC 44,1 kHz, 16,20 s, 486 frames, faststart. OK.
- **MP4 × render.py:** 10 frames-chave em seco: diferença média 2,25–2,35 (só grão). OK.
- **Frames:** 486 varridos; prancha vista com 21 frames (capa, trocas #115–#122 e #180–#184, ficha, CTA).
- **Margem:** x 96–984, y 244–1585 em todos os frames. OK.
- **Resumo do topo:** 46 px; título x 96–660, preço x 779–984: vão de 119 px. OK.
- **Laranja:** 1 bloco por tela (preço #57–#115, "Ninguém" #184–#485); sublinhado branco. OK.
- **Texto × voz:** COMBO #0 · GRILLATO +2 · PRA 2 +5 · R$ 72,90 −9 contra "setenta" (exceção a) · — Escolhe você. +24 ("você.") · — Não, +26 · escolhe você. +8 · Ninguém +22 · precisa escolher: +26 · 2× Da Casa Especial +24 · 400g de batata 0 · 1 Coca +16 · 1 Guaraná +9 · Pede +33 · pelo +24 · link +3 · da +26 · bio +5. OK.
- **Pausa:** 0,500 s a −35 dB (0,515 / 0,490). OK. **Efeitos:** 1,912 s, 6,130 s ("Ninguém" opaco em 6,133 s) e 12,853 s. OK.

**Causa comum dos quadros vazios (os 5 vídeos):** no `render.py`, as trocas são `w(k) - .05` e a `saida()` da tela anterior termina nesse instante, mas o elemento novo só aparece no frame seguinte à palavra (ou mais tarde). Resultado: 3 a 5 frames sem texto central em cada troca. Correção pedida (vale para todos): a saída da tela anterior termina **no 1º frame visível do elemento novo** (ex.: `B = ceil(w(k)*30)/30`, saída de 0,10 s terminando em B, ou corte seco nesse frame). Critério de aceite: no máximo 1 frame com a faixa y 470–1400 abaixo de 3.000 px claros (lum > 60).
**Resumo do topo em corte seco (os 5 vídeos):** o resumo usa `c.ap(B - .1, .24)` dentro do `else`, então só é desenhado a partir de B e salta de 0 para 83–88% de opacidade em 1 frame. Correção: desenhar o resumo fora do `if t < B` a partir de `B - .1` (não colide com a tela A: resumo até y 449, tela A a partir de y 465), ou usar `c.ap(B, .18)`.

### Conferência da rodada 1
| # R1 | Situação | Medida na v3 |
|---|---|---|
| 1 | OK | 46 px, vão de 119 px |
| 2 | OK | Exceção (a): 1,900 s contra "setenta" 1,909 s |
| 3 | **PARCIAL** | O texto agora entra em "você." (+24 ms), mas #117–#121 (3,900–4,033 s) ficam 5 frames sem texto central (eram 630 ms) |
| 4 | **NÃO CORRIGIDO** | #179–#183 (5,967–6,100 s): 5 frames vazios antes de "Ninguém" (#184). Eram 3 |
| 5 | OK | Sublinhado branco |
| 6 | OK no vídeo (decisão b); **legenda não corrigida** | Legenda: "R$ 72,90." sem canal |
| 7 | OK | COMBO 100% no #0 |
| 8 | OK | `cenas.md` entregue |
| fato 7 | **NÃO CORRIGIDO** | A nota da `legenda.md` ainda diz "Cashback só ligado ao Anota Aí e ao WhatsApp", e a legenda não cita cashback |

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Combo Grillato pra 2 R$ 72,90 | tela A, resumo, legenda | Tabela | — |
| 2 | 2 Da Casa Especial, 400g de batata, 1 Coca, 1 Guaraná | ficha, legenda | Tabela (molhos omitidos: permitido) | — |
| 3 | Link da bio, Arapongas, preços do Anota Aí e WhatsApp | CTA, voz, rodapé | Canais / Marca | — |
| 4 | Legenda: R$ 72,90 sem canal | legenda.md, linha 3 | Regra 4. **DEFEITO** (pedido na R1, item 6) | item 3 |
| 5 | Nota de autochecagem fala de cashback que a legenda não tem | legenda.md, última linha | **DEFEITO** (R1, fato 7) | item 4 |
| 6 | Armadilhas e teste do genérico | vídeo + legenda | Nenhuma armadilha; passa no genérico | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 3,900–4,033 s (#117–#121) | 5 frames sem texto central entre a tela A e "— Escolhe você." (#122). | Quadros vazios (R1 item 3) | Saída de A terminando em #122 (4,067 s); ver causa comum. | animador |
| 2 | 5,967–6,100 s (#179–#183) | 5 frames vazios antes do pop de "Ninguém" (#184, 6,133 s). | Quadros vazios (R1 item 4) | Tela B até #184, sem saída antes do pop (ou saída de 0,10 s terminando em 6,133 s). | animador |
| 3 | legenda.md, linha 3 | "R$ 72,90." sem canal. | Regra 4 (R1 item 6) | "R$ 72,90 no Anota Aí e no WhatsApp." | social-midia |
| 4 | legenda.md, nota final | Autochecagem cita cashback que não existe na legenda. | checagem-de-fatos (R1 fato 7) | Trocar a nota para o que a legenda tem de fato, ou incluir "10% de cashback no Anota Aí e no WhatsApp" e manter a nota. | social-midia |
| 5 | 4,000 s (#120) | Resumo do topo salta de 0 para 83% em 1 frame. | Transições | Ver "Resumo do topo em corte seco". | animador |
