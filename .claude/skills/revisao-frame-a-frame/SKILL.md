---
name: revisao-frame-a-frame
description: Analisa um MP4 renderizado frame a frame e com medições (margem, tempo do texto contra a voz, laranja por tela, pausa, efeitos sonoros) até aprovar sem ressalvas.
---

# Skill: revisao-frame-a-frame

**Agente responsável:** `revisor` · **Origem:** Executada de verdade nos vídeos do Supremo Duplo e do aviso de fim de ano: pegou o preço cortado, "OUTROS DIAS" estourando a margem, o resumo passando da borda e a pausa de 0,75 s.

## Quando usar
Em todo vídeo, a cada versão renderizada, antes de ir para o pacote.

## Entrada necessária
- MP4 da versão N
- `roteiro.md`, `cenas.md`, `tempos.json`
- `motion/BRIEF.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. **Técnico:** confirme com `ffprobe` 1080x1920, 30 fps, h264/aac e duração de 12 a 20 s.
2. **Frames:** extraia frames de 0,1 em 0,1 s em torno de cada palavra que dispara um elemento (0,2 s antes até 0,3 s depois) e um frame a cada 0,5 s no resto. Monte pranchas e **olhe cada uma**.
3. **Margem:** varra os pixels claros e laranja; nada em x<80, x>1000 ou y>1620.
4. **Destaque:** conte os blocos de laranja `#ff6a1a` por frame; no máximo 1 por tela, além do preço.
5. **Sincronia:** compare o primeiro frame visível de cada texto com o tempo da palavra em `tempos.json`; tolerância de 1 frame (33 ms). Texto antes da voz é defeito.
6. **Pausa:** meça com `silencedetect` a pausa antes do preço ou do resultado: 0,50 s ± 0,05.
7. **Som:** os transientes de efeito ficam só em preço, virada e CTA (± 50 ms); a música não compete com a voz.
8. **Fatos:** rode `checagem-de-fatos` no texto da tela e na narração.
9. Escreva a rodada no `revisao.md` e devolva ao animador ou ao voz-som. Repita até não sobrar nenhum item.
10. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
`revisao.md` com uma seção por rodada: `## Rodada N — arquivo` · veredito · tabela `| # | Tempo | Defeito | Regra | Correção pedida | Responsável |`.

## Critério de qualidade
- Todo defeito tem tempo exato e correção concreta ("reduzir de 132 para 116 px").
- Na rodada seguinte, confira primeiro os defeitos anteriores.
- Só escreva APROVADO SEM RESSALVAS com zero itens.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
