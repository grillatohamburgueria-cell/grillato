---
name: video-sem-cara-de-ia
description: Produz um vídeo vertical 1080x1920 de 12 a 20 s com voz pt-BR, texto sincronizado palavra a palavra, animação de caminho, uma fonte, destaque único, efeito sonoro só nas viradas e pausa antes do resultado. Revisão frame a frame até aprovar.
---

# Skill: video-sem-cara-de-ia

**Agente responsável:** `editor-motion` · **Origem:** Executada de verdade: vídeo do Supremo Duplo (20/12) e aviso de fim de ano, versões A e B (21–22/12). A versão B foi aprovada.

## Quando usar
Para todo Reel ou story em vídeo de produto, aviso ou campanha.

## Entrada necessária
- Tema e produto
- Fatos do CONTEXTO
- Canal de CTA
- Vídeo real do produto (opcional, para o fundo)

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. **Roteirista:** escreve o roteiro com produto e preço até 2 s, a pausa marcada com "..." e a duração estimada (cerca de 2,6 palavras por segundo a 1,1×).
2. **Designer de cenas:** monta a tabela de cenas em 1080x1920, medindo a linha mais larga de cada cena (≤ 888 px úteis).
3. **Voz e som:** uma geração no ElevenLabs (voz `o1OFbwdvCgUIEgO4HfqF`, `eleven_multilingual_v2`). Salve `audio/voz.mp3` e o campo `words` como `audio/palavras.json` (`[[palavra, ini, fim], …]`). Depois rode `python3 motion/lib/audio_pipeline.py <pasta> --preco <idx> --virada <idx> --cta <idx> [--velocidade 1.05]`: ele acelera, ajusta a pausa até a **medida** dar 0,50 s, gera a música com ducking e os efeitos só nas marcas, e escreve `audio/mix.wav` e `tempos.json`.
4. **Animador:** `render.py` com o motor `motion/lib/editorial.py` (modelos em `motion/videos/2026-12-29-*/render.py`). O motor mede as caixas e lista o que sai da área segura. Texto com várias palavras entra na última palavra falada. O cabeçalho é neutro. Cada texto entra no tempo da sua palavra, os benefícios se acumulam e o produto sobe como resumo em branco. **1 render por vez.**
5. **Revisor:** roda `revisao-frame-a-frame`. Volte ao passo 4 (ou 3) até APROVADO SEM RESSALVAS.
6. **Copywriter:** escreve a legenda com `legenda-instagram`.
7. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Pasta `motion/videos/<data>-<tema>/` com `roteiro.md`, `cenas.md`, `tempos.json`, `render.py`, `revisao.md`, `legenda.md` e o MP4 final (fora do git) · prompt de refazer.

## Critério de qualidade
- Preço visível e falado até cerca de 2 s.
- Nenhum texto antes da voz.
- No máximo um laranja por tela (além do preço).
- Pausa de 0,50 ± 0,05 s.
- Efeitos só nas marcas.
- Nada fora da área segura.
- Sem gradiente, sem pílula, sem botão: layout editorial (regra 10).
- Ângulo declarado e número real da Grillato (regra 8). Nenhuma cortesia (regra 1).
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
