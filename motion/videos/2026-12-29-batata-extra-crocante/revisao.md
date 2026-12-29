# Revisão: Batata Extra Crocante 400g

Skills usadas: `revisao-frame-a-frame` e `checagem-de-fatos` (revisor). Nada publicado.

## Rodada 1 — grillato_batata_extra_crocante_v2.mp4
Veredito: REPROVADO

### Medições
- **Técnico (ffprobe):** 1080x1920, 30/1 fps, H.264 High yuv420p, AAC LC 44,1 kHz mono (~181 kb/s), 13,20 s, 396 frames. Áudio do MP4 alinhado com `audio/mix.wav` (defasagem 0 amostras). OK.
- **Frames:** os 396 frames foram analisados por script (caixa do conteúdo, laranja, entrada de cada elemento). 133 frames foram montados em 12 pranchas (0,1 s em torno de cada uma das 22 palavras-gatilho, de −0,2 a +0,3 s, e 0,5 s no resto) e todas foram vistas. Recortes em resolução cheia: tela 2 em 5,9 s e tela final em 13,0 s.
- **Margem:** o conteúdo vai de x 98 a 975 e de y 254 a 1528 em todos os frames, inclusive no pop do preço (escala 1,16) e do botão (1,12). Pop do botão medido: x 103–973 em 11,000 s e 140–939 depois. O rodapé fixo ocupa y 1567–1602 (ver item 8).
- **Laranja #ff6a1a:** um elemento por tela. Tela 1: "R$ 29,90" (1,93–3,07 s). Tela 2: "ou não." (5,70–6,23 s). Tela 3: "10%" (9,37 s em diante). O preço no topo, como resumo, volta ao branco. OK.
- **Texto × voz (primeiro frame visível × `tempos.json`):** BATATA +33 ms · EXTRA +14 · CROCANTE +15 · R$ 29,90 −2 · 400g +7 · Dá pra dividir... +35 · ou não. +39 · pedindo pelo +32 · Anota Aí +35 · ou +39 · WhatsApp +18 · ainda volta +21 · 10% +13 · de +27 · cashback +28 · botão +10 · PELO +11 · LINK +12 · DA +3 · BIO +25. Nenhum texto entra antes da voz. Os blocos "pedindo pelo", "Dá pra dividir..." e "ainda volta" entram na primeira palavra, como pede o `cenas.md`, e nenhum deles revela o resultado.
- **Gancho:** produto em 0,033 s e preço em 1,933 s. OK.
- **Pausa antes do preço:** `silencedetect` (−35 dB) em `voz_final.wav` mede 1,399 → 1,899 s = **0,500 s**. OK. No MP4, a −35 dB não aparece silêncio porque a música preenche a pausa: −33,8 dBFS RMS, contra −36,0 dBFS sob a voz. A pausa é de voz, como previsto no pipeline.
- **Efeitos sonoros:** o resíduo (mix − voz) tem só 3 transientes: 1,876 s (marca do preço 1,899, −23 ms), 5,672 s (virada 5,694, −22 ms) e 10,968 s (CTA 10,990, −22 ms). Não há outros. OK dentro de ±50 ms (ver item 9).
- **Música:** voz em −19,8 dBFS RMS nas palavras. A música sob a voz fica em −36,0 dBFS (16 dB abaixo) e sobe só 2 dB na pausa. Não compete. OK.
- **Fonte:** só Inter (Black, ExtraBold e Bold), nenhuma cursiva. Acentos conferidos em resolução cheia ("Dá", "Aí", "não"). OK.

### Checagem de fatos
| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |
|---|---|---|---|---|
| 1 | Batata Extra Crocante, R$ 29,90 | voz 0–3,2 s; tela 1; topo das telas 2 e 3 | Tabela: "Batata Extra Crocante 400g · R$ 29,90" | — |
| 2 | 400 gramas / "400g" | voz 3,24 s; tela 2; topo da tela 3 | Mesma linha (400g) | — |
| 3 | "Dá pra dividir... ou não." | voz 4,7 s; tela 2 | Tom, não é promessa (é a mesma linha do story de 26/12) | — |
| 4 | 10% de cashback pedindo pelo Anota Aí ou pelo WhatsApp | voz 6,3–10,8 s; tela 3 | "Cashback: 10% no Anota Aí e no WhatsApp (confirmado)" | — |
| 5 | "Pede pelo link da bio" | voz 11 s; botão | "Canais de pedido: Anota Aí (link da bio)" | — |
| 6 | R$ 29,90 aparece sem canal (o canal só aparece ligado ao cashback) | 1,93 s até o fim | Regra 4 e "preços confirmados são os do Anota Aí e WhatsApp". **DEFEITO leve** | Ver item 4 da tabela de defeitos |
| 7 | Armadilhas: Classic Bacon, cortesia, iFood/Keeta, desconto, frete, prazo, horário | peça inteira | Nenhuma ocorrência | — |

### Defeitos
| # | Tempo | Defeito | Regra | Correção pedida | Responsável |
|---|---|---|---|---|---|
| 1 | 6,233 → 6,267 s (#187 → #188) | Corte seco da tela 2 para a tela 3: "400g", "Dá pra dividir..." e "ou não." somem de um frame para o outro, sem saída. No mesmo frame, a linha 2 do topo troca de "R$ 29,90" para "400g · R$ 29,90", e o preço salta de x≈99 para x≈260. É palavra pulando sem motivo. | BRIEF, estilo 3 (caminho; nada pulando) | Saída da tela 2 em 0,18 s (fade + subida de 30 px) entre 6,16 s (fim de "não.") e 6,25 s. No topo, fazer "400g ·" entrar pela esquerda enquanto "R$ 29,90" desliza até a nova posição em 0,25 s (interpolar o x), sem troca instantânea. | animador |
| 2 | 3,067 → 3,233 s (#92 → #97) | A tela 1 sai em 2 frames (#92 cheia, #93 com cerca de 40%, #94 vazia), e #94–#96 (3,133–3,200 s) ficam só com o fundo e o rodapé: é uma piscada vazia de 100 ms. O nome do produto não vai para o topo, some e reaparece pequeno. | BRIEF, estilo 3 e referência aprovada ("produto no topo como resumo") | Levar BATATA / EXTRA / CROCANTE e R$ 29,90 até a posição do topo (Black 152 → 60, y 470 → 240; preço → y 316, laranja → branco) em cerca de 0,25 s, entre 3,0 e 3,25 s. Se não der, cruzar as telas, com o topo começando a entrar em 3,07 s, e sem nenhum frame vazio. | animador |
| 3 | 6,25 – 13,2 s | O topo repete "400g" em duas linhas seguidas: "400g · R$ 29,90" (y 324–381) e "400g · dá pra dividir (ou não)" (y 412–451). | BRIEF, estilo 2 (hierarquia limpa); `cenas.md` | Linha cinza (Bold 40, y 404) passa a "dá pra dividir (ou não)", com 425 px de largura. | designer-cenas + animador |
| 4 | 1,93 s – fim | O preço R$ 29,90 não diz o canal. A narração liga Anota Aí e WhatsApp só ao cashback. Na revisão de 21/12, o mesmo caso foi tratado como defeito. | CONTEXTO, regra 4 ("preços confirmados são os do Anota Aí e WhatsApp") | No topo da tela 3, nova linha Bold 40 cinza em y 462: "preço do Anota Aí e do WhatsApp" (657 px), entrando com "WhatsApp" (8,149 s) e não antes, para não adiantar a voz. A `legenda.md` também precisa dizer "preço e cashback no Anota Aí e no WhatsApp", sem citar iFood nem Keeta. | Diretor (decide) + designer-cenas + animador |
| 5 | 3,47 – 6,23 s | Na tela 2, a perna do "g" de "400g" termina em y 914 e "Dá pra dividir..." começa em y 939. São 25 px sob um título de 300 px, e o "g" quase encosta no texto de baixo. | Legibilidade / espaçamento | Mover "Dá pra dividir..." de y 920 para 950 e "ou não." de 1040 para 1070. O vão fica em cerca de 55 px, e "ou não." termina em y 1217. | animador |
| 6 | 10,10 s – fim | "de" e "cashback" (x 605) não se alinham com "10%". A base de "cashback" fica em y 1304 e a de "10%" em y 1285, 19 px abaixo. O vão horizontal de 62 px está bom. | Legibilidade / espaçamento (ponto 8) | Subir "de" de y 1150 para 1131 e "cashback" de 1230 para 1211, para a base de "cashback" coincidir com a de "10%" (y 1285). | animador |
| 7 | 7,77 s – fim | "ou", entre as pílulas, fica 9 px abaixo do texto da pílula: base em y 742, contra 733 em "Anota Aí". | Alinhamento | "ou" de y 680 para 671 (ou âncora "ls" na base y 733). | animador |
| 8 | 0 – 13,2 s | O rodapé "@grillato_ofc · Arapongas-PR" ocupa y 1567–1602: as pernas de "p" e "g" passam 2 px da linha de 1600. | BRIEF: "nada abaixo de y=1600" | Âncora do rodapé de y 1560 para 1554 (fim em y 1596). | animador |
| 9 | 1,876 s / 5,672 s / 10,968 s | Os efeitos estão dentro de ±50 ms da marca, mas chegam 60 a 130 ms antes de o elemento ficar legível. Preço: 31% de opacidade em 1,933 s, 100% só em 2,000 s. "ou não.": 9% em 5,700 s e 48% em 5,733 s. Botão: 9% em 11,000 s e 70% em 11,067 s. O som adiantado fica perceptível. | Som na mudança importante, junto com a imagem | Animador: no preço, em "ou não." e no botão, opacidade de pelo menos 80% já no primeiro frame (rampa de 0,03 s), mantendo o pop de escala. Voz-som: disparar o efeito em marca + 0,02 s (hoje é marca − 0,02 s), ainda dentro de ±50 ms. | animador + voz-som |

**Observação (não é defeito de regra):** o MP4 tem 64 MB e 38,9 Mb/s para 13,2 s, por causa do grão aleatório a cada frame. O Instagram vai recomprimir e borrar esse grão. Sugestão: grão fixo ou em 8 fps, ou CRF 20.

Próxima rodada: conferir primeiro os itens 1 a 9 na v3.
