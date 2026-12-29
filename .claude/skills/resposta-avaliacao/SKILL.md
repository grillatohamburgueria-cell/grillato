---
name: resposta-avaliacao
description: Rascunha a resposta a uma avaliação ou comentário (iFood, Google, Instagram): humana, específica, sem promessa não autorizada.
---

# Skill: resposta-avaliacao

**Agente responsável:** `gestor-reputacao` · **Origem:** Sem execução registrada nesta conversa.

## Quando usar
Toda avaliação negativa ou neutra, e as positivas relevantes.

## Entrada necessária
- Texto da avaliação (sem dados pessoais além do primeiro nome)
- Canal
- O que o Rodrigo sabe do pedido, se souber

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Classifique: elogio, problema de produto, entrega, atendimento ou preço.
2. Escreva de 2 a 4 frases: agradece pelo nome, reconhece o ponto específico, diz o que muda e convida a falar no WhatsApp quando houver o que resolver.
3. Não prometa reembolso, brinde ou desconto sem o sim do Rodrigo. Não culpe o cliente nem o entregador.
4. Rode `checagem-de-fatos`.
5. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Rascunho pronto para colar, com a nota "enviar só após o sim do Rodrigo".

## Critério de qualidade
- Nenhuma promessa não autorizada.
- Nada de resposta genérica copiada.
- Nenhum dado pessoal no git.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
