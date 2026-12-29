---
name: precificacao-por-canal
description: Calcula ou revisa o preço de um item por canal (Anota Aí/WhatsApp × iFood × Keeta) considerando as taxas, usando a skill de plugin `grillato-precificacao-multicanal`.
---

# Skill: precificacao-por-canal

**Agente responsável:** `especialista-cardapio` · **Origem:** Sem execução registrada nesta conversa. A skill de plugin `grillato-precificacao-multicanal` já existe no ambiente.

## Quando usar
Quando o Rodrigo quer saber quanto cobrar em cada app ou revisar a margem de um item.

## Entrada necessária
- Item e preço atual no Anota Aí
- Custo do item (o Rodrigo informa; não fica no git)
- Taxas do canal

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Rode a skill de plugin `grillato-precificacao-multicanal` com os dados.
2. Mostre a conta passo a passo (taxa %, mensalidade rateada, preço sugerido).
3. Marque o resultado como **proposta**: preço só vira fato depois do sim do Rodrigo, e aí entra no CONTEXTO.
4. Rode o `/codex:adversarial-review` (decisão de preço) ou declare que está indisponível.
5. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Tabela por canal: preço atual, taxa, valor líquido e preço proposto, com a conta.

## Critério de qualidade
- Custo e margem não vão para o git.
- Nenhum preço novo usado em peça antes do sim do Rodrigo.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
