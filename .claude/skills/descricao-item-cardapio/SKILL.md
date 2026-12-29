---
name: descricao-item-cardapio
description: Escreve a descrição de um item do cardápio (até 140 caracteres para app) usando só os ingredientes confirmados.
---

# Skill: descricao-item-cardapio

**Agente responsável:** `especialista-cardapio` · **Origem:** Sem execução registrada nesta conversa.

## Quando usar
Item novo, item com descrição fraca ou revisão do cardápio.

## Entrada necessária
- Item
- Ingredientes **confirmados** (CONTEXTO ou Rodrigo)
- Canal (o limite de caracteres muda)

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Se o item não tem ingredientes no CONTEXTO, **pare e pergunte**. Não descreva por suposição.
2. Escreva 2 opções: uma direta (lista do que vem) e uma apetitosa (mesmos itens, com verbo e textura).
3. Respeite o que o item **não** tem (ex.: o Tropical é sem abacaxi). Não insinue o contrário.
4. Conte os caracteres e rode `checagem-de-fatos`.
5. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Duas opções de descrição com a contagem de caracteres e a lista de ingredientes usados.

## Critério de qualidade
- 100% dos ingredientes citados estão confirmados.
- Dentro do limite do canal.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
