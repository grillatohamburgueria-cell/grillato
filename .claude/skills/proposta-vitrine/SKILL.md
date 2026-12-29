---
name: proposta-vitrine
description: Rascunha uma proposta de vitrine (destaque pago ou exposição em app ou parceiro) com custo, retorno esperado com conta e riscos, para decisão do Rodrigo.
---

# Skill: proposta-vitrine

**Agente responsável:** `comercial` · **Origem:** Sem execução registrada nesta conversa. O significado exato de "vitrine" deve ser confirmado na primeira execução.

## Quando usar
Quando surgir uma oferta de destaque ou vitrine (app de delivery, parceiro local) ou quando o Rodrigo quiser avaliar uma.

## Entrada necessária
- **Qual vitrine** (o Rodrigo define: app, parceiro, espaço físico)
- Custo e condições oferecidos (documento ou print)
- Item ou combo de foco
- `/CONTEXTO.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Confirme com o Rodrigo o que é a vitrine e as condições. Não suponha preço de anúncio.
2. Calcule o ponto de equilíbrio: quantos pedidos a mais pagam o custo, usando o valor líquido por canal (taxas do CONTEXTO).
3. Liste os riscos: contrato, fidelidade, impacto no preço por canal e dependência do app.
4. Recomende uma de três: testar, negociar ou recusar.
5. Rode o `/codex:adversarial-review` (decisão de vitrine) ou declare que está indisponível.
6. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Proposta de 1 página: o que é · custo · conta do ponto de equilíbrio · riscos · recomendação · "preciso do seu sim para contratar".

## Critério de qualidade
- Toda conta é reproduzível.
- Nenhum compromisso assumido.
- Os números de custo vêm de documento.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
