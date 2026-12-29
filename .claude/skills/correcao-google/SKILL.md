---
name: correcao-google
description: Prepara a lista de correções do perfil da Grillato no Google (horário, telefone, link de pedido, categoria, fotos), comparando com o CONTEXTO. Não altera o perfil.
---

# Skill: correcao-google

**Agente responsável:** `gestor-reputacao` · **Origem:** Sem execução registrada nesta conversa.

## Quando usar
Quando o horário muda (feriados), quando um cliente reclama de informação errada, ou mensalmente.

## Entrada necessária
- Print ou link público do perfil no Google
- `/CONTEXTO.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Leia o perfil público (só leitura) ou o print.
2. Compare horário (incluindo os horários especiais de feriado), telefone, link de pedido (Anota Aí), nome e categoria.
3. Para feriados, use só datas confirmadas. Datas pendentes ficam como "aguardando confirmação".
4. Escreva o passo a passo para o Rodrigo aplicar no Google Perfil da Empresa, ou para aplicar por conector depois do sim dele.
5. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Tabela `| Campo | No Google | Correto (CONTEXTO) | Ação |` e um passo a passo de até 6 itens.

## Critério de qualidade
- Nenhuma alteração feita sem o sim.
- Nenhum horário não confirmado.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
