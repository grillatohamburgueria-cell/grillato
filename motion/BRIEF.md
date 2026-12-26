# Grillato Motion — briefing único da equipe

Todo agente lê este arquivo antes de começar. Se algo aqui conflitar com o pedido do Rodrigo, vale o pedido do Rodrigo.

## Marca
- Grillato Hamburgueria Artesanal · @grillato_ofc · delivery em Arapongas-PR.
- Público: maioria de Arapongas, mulheres de 25 a 34 anos.
- Tom: direto, honesto e apetitoso. Nunca culpar o cliente por usar aplicativo.
- Cores: preto/carvão `#141110`, laranja brasa `#ff6a1a`, branco quente `#f4ece6`, cinza de apoio `#a8988c`, cartão `#251f1c`.
- Logo oficial: `motion/assets/logo_grillato_oficial.jpg` (fundo preto). Use sempre esta, só recortando as bordas pretas e escalando proporcionalmente (mistura "screen" sobre fundo escuro). Nunca redesenhe nem distorça. A logo antiga com anel de fogo não é mais usada.
- Fonte: **Inter** (já instalada em `/usr/share/fonts/opentype/inter/`). Use Black, ExtraBold e Bold. Nunca troque de família e nunca use cursiva.

## Fatos confirmados (use só estes)
| Produto / fato | Valor |
|---|---|
| Smash Grillato Classico | R$ 29,90, com 100g de batata inclusa |
| Grillato Tropical | R$ 26,90 no Anota Aí (no iFood é R$ 28,90). Inclui 100g de batata e é o item mais pedido |
| Combo Grillato pra 2 | R$ 72,90 |
| Grillato Supremo Duplo | R$ 42,90 |
| Por conta da casa | batata, molhos e chocolate |
| Cashback | 10% pedindo pelo Anota Aí ou pelo WhatsApp |
| Horários | terça a quinta 18h30–22h · sexta e sábado 18h30–00h |

**Proibido:**
- "Classic Bacon R$ 26,90".
- Inventar preço, ingrediente, desconto, prazo de entrega ou frete grátis.
- Dizer que um preço vale no iFood ou na Keeta sem confirmação, porque o preço pode ser diferente por canal.
- Associar o cashback a iFood ou Keeta.

Se faltar um fato, **pare e pergunte ao Rodrigo** antes de escrever ou animar.

## Regras de estilo (sem cara de IA)
1. **Fonte:** uma fonte pesada do início ao fim. Varie tamanho e peso, nunca a família.
2. **Destaque:** laranja só na palavra que muda o sentido, e no preço. No máximo um destaque por frase e um por tela. Quando um elemento já destacado sobe para o topo como resumo, ele volta a ser branco.
3. **Caminho:** a animação mostra o caminho da ideia (produto → o que vem junto → preço → onde pedir). Os benefícios se acumulam na tela. Nada de palavra pulando sem motivo.
4. **Tempo:** gancho com produto e preço nos 2 primeiros segundos. Nenhum texto aparece antes da palavra correspondente na voz.
5. **Som:** efeito sonoro só nas mudanças importantes (preço, virada, CTA). Pausa de cerca de 0,5 s antes do resultado ou do preço. Música de fundo baixa, que abaixa quando a voz entra.

## Especificação técnica
- 1080x1920, 30 fps, H.264 (yuv420p, perfil high) + AAC 192k, `+faststart`. Duração de 12 a 20 s.
- Áreas seguras do Reels: texto entre y=220 e y=1600 e entre x=96 e x=984. Nada abaixo de y=1600, onde ficam a legenda e os botões do Instagram.
- Margem mínima de 80 px entre qualquer texto e a borda.
- Voz: ElevenLabs, voz "Paulo – Social media" (`o1OFbwdvCgUIEgO4HfqF`), modelo `eleven_multilingual_v2`, 1 geração por vez. A ferramenta devolve o tempo de cada palavra: use esses tempos. Valores falados por extenso no prompt ("quarenta e dois e noventa").
- Montagem: Python + Pillow + FFmpeg (pipeline já aprovado em `motion/referencia/`). Remotion só se o Diretor aprovar a troca.
- Pasta de trabalho de cada vídeo: `motion/videos/<AAAA-MM-DD>-<tema>/`, com `roteiro.md`, `cenas.md`, `tempos.json`, `audio/`, `render.py`, `revisao.md`, `legenda.md` e o MP4 final. Os MP4 e os áudios ficam fora do git (`.gitignore`).

## Referência aprovada
O "Aviso de fim de ano – versão B" foi aprovado pelo Rodrigo. Os scripts estão em `motion/referencia/`:
- produto no topo como resumo;
- itens que se acumulam;
- cartões de calendário que são riscados;
- preço com um "pop" curto;
- canais em pílulas;
- botão de CTA branco.

Esse é o padrão visual a seguir.

## Regra final
Nada é publicado sem aprovação explícita do Rodrigo. A equipe entrega arquivos, e ele decide.
