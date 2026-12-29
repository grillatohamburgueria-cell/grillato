---
name: plano-para-aprovacao
description: Transforma um pedido simples do Rodrigo em plano curto (quem faz, o quê, ordem, custo) e nas perguntas de fato que faltam.
---

# Skill: plano-para-aprovacao

**Agente responsável:** `diretor` · **Origem:** Executada de verdade: perguntas de confirmação antes do carrossel (19/12), do aviso de fim de ano (21/12) e da equipe de motion (26/12).

## Quando usar
No começo de todo pedido que gasta créditos, envolve mais de um agente ou leva mais que alguns minutos.

## Entrada necessária
- Pedido do Rodrigo, na linguagem dele
- `/CONTEXTO.md`
- `/EQUIPE.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Reescreva o pedido em uma frase: o que será entregue, para qual canal e formato.
2. Liste os fatos que a peça vai usar e marque cada um como **confirmado** (está no CONTEXTO) ou **falta** (pergunta).
3. Escolha os agentes e as skills pela tabela da `EQUIPE.md`. Respeite os limites: no máximo 2 agentes ao mesmo tempo e 1 render por vez.
4. Estime o custo: créditos do ElevenLabs (cerca de 230 por narração de 15 s), tempo e qualquer gasto.
5. Mostre ao Rodrigo em até 5 linhas: entrega, etapas, custo e **só** as perguntas de fato. Decisões com padrão óbvio você toma e informa.
6. Espere o sim do plano quando houver custo. Sem custo e com pedido claro, siga.
7. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Mensagem curta ao Rodrigo: **Entrego:** … · **Etapas:** … · **Custo:** … · **Preciso saber:** (no máximo 3 perguntas, cada uma com opções).

## Critério de qualidade
- Nenhuma pergunta sobre algo que já está no CONTEXTO.
- Nenhuma suposição de fato da operação.
- O plano cabe numa tela de celular.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
