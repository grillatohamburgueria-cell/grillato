# Grillato Motion — briefing único da equipe

Todo agente de motion lê `/CONTEXTO.md` e depois este arquivo. Se algo aqui conflitar com o pedido do Rodrigo, vale o pedido do Rodrigo.

## Marca
- Grillato Hamburgueria Artesanal · @grillato_ofc · delivery em Arapongas-PR.
- Público: maioria de Arapongas, mulheres de 25 a 34 anos.
- Tom: direto, honesto e apetitoso. Nunca culpar o cliente por usar aplicativo.
- Cores: preto/carvão `#141110`, laranja brasa `#ff6a1a`, branco quente `#f4ece6`, cinza de apoio `#a8988c`, cartão `#251f1c`.
- Logo oficial: `motion/assets/logo_grillato_oficial.jpg` (fundo preto). Use sempre esta, só recortando as bordas pretas e escalando proporcionalmente (mistura "screen" sobre fundo escuro). Nunca redesenhe nem distorça. A logo antiga com anel de fogo não é mais usada.
- Fonte: **Inter** (já instalada em `/usr/share/fonts/opentype/inter/`). Use Black, ExtraBold e Bold. Nunca troque de família e nunca use cursiva.

## Fatos
Os fatos ficam **somente** em `/CONTEXTO.md`: preços, cashback, horários e a proibição de cortesia (não existe batata, molho nem chocolate por conta da casa). Leia esse arquivo antes de qualquer roteiro ou arte. Este briefing traz apenas o padrão técnico de motion.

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
- Montagem: Python + Pillow + FFmpeg (`motion/lib/`). Remotion, LottieFiles e motionmaxxing foram auditados em 29/12 (`entregas/2026-12-29-auditoria-repos-animacao/PARECER.md`) e não estão instalados.
- Pasta de trabalho de cada vídeo: `motion/videos/<AAAA-MM-DD>-<tema>/`, com `roteiro.md`, `cenas.md`, `tempos.json`, `audio/`, `render.py`, `revisao.md`, `legenda.md` e o MP4 final. Os MP4 e os áudios ficam fora do git (`.gitignore`).

## Padrão visual atual (desde 29/12/2026): motor editorial
Use `motion/lib/editorial.py`. A versão B de 22/12 (`motion/referencia/`) fica só como histórico: ela usava pílulas, botão e gradiente, que a regra 10 do CONTEXTO agora proíbe.
- **Fundo:** chapado `#0f0c0b`, com grão de filme leve. Sem gradiente.
- **Cabeçalho de revista:** "GRILLATO · ARAPONGAS" + "Nº do ângulo" e um fio fino. O título do cabeçalho é neutro ("Cardápio Grillato"): nunca antecipa o tema.
- **Texto:** grande, alinhado à esquerda. Listas em formato de ficha, com fios entre as linhas. CTA como linha sublinhada em laranja, nunca como botão ou pílula.
- **Sincronia:** texto com várias palavras entra na **última** palavra falada que ele mostra. **Exceção (decisão do Diretor, 29/12):** um número lido como unidade (preço "R$ 26,90", "75", "R$ 7,29", "10%", "400g") entra na **primeira** palavra do número. Sem essa exceção, o preço passaria de 2 s e quebraria a regra do gancho.
- **Troca de cena:** a cena seguinte começa exatamente na palavra do seu 1º elemento, sem tela vazia. O 1º frame do vídeo já mostra o 1º elemento (capa).
- **Laranja:** só no preço e na palavra de virada. O sublinhado do CTA é branco.
- **Canal do preço:** o rodapé diz "preços do Anota Aí e WhatsApp" (o preço do iFood e da Keeta não é confirmado).
- **Pop:** o pop de preço e de virada cresce só para a direita (borda esquerda presa na margem).
- **Áudio:** `motion/lib/audio_pipeline.py`.
- **Modelos prontos:** `motion/videos/2026-12-29-*/render.py`.

## Regra final
Nada é publicado sem aprovação explícita do Rodrigo. A equipe entrega arquivos, e ele decide.
