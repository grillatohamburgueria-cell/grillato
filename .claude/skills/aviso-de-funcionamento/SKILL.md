---
name: aviso-de-funcionamento
description: Comunica fechamento, folga, horário especial ou volta (story ou vídeo), com datas conferidas no calendário e sem afirmar dia não confirmado.
---

# Skill: aviso-de-funcionamento

**Agente responsável:** `editor-motion` · **Origem:** Executada de verdade: aviso de fim de ano (21–22/12) e story de volta (26/12).

## Quando usar
Feriados, folgas, horário reduzido, volta de pausa.

## Entrada necessária
- Datas e horários **confirmados pelo Rodrigo na conversa**
- Canais em funcionamento
- Produto de foco (opcional)

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Confira cada data no calendário (dia da semana) e contra o horário normal do CONTEXTO.
2. Liste o que **não** está confirmado (ex.: 31/12, 01/01, 02/01) e não cite esses dias.
3. Escolha o formato: story estático (`arte-story-designer`) ou vídeo (`video-sem-cara-de-ia`).
4. Mostre os dias como cartões de calendário que vão sendo riscados, ou o horário em destaque. Os canais aparecem como pílulas.
5. Atualize o histórico do CONTEXTO depois da aprovação.
6. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Peça (PNG ou MP4) · legenda · lista de datas com status (confirmado / pendente).

## Critério de qualidade
- Nenhuma data ou horário sem confirmação.
- Dia da semana correto.
- Canais corretos para aquele período.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
