---
name: montar-equipe-agentes
description: Cria ou atualiza agentes (`.claude/agents/*.md`) e skills (`.claude/skills/*/SKILL.md`) da Grillato a partir do que já foi executado, mantendo CONTEXTO.md como fonte única.
---

# Skill: montar-equipe-agentes

**Agente responsável:** `ti-automacao` · **Origem:** Executada de verdade: equipe de motion (26/12) e este upgrade (29/12).

## Quando usar
Quando o Rodrigo pede um agente novo, uma skill nova ou uma mudança no modo de trabalho da equipe.

## Entrada necessária
- Pedido do Rodrigo
- Tarefas que já foram executadas (histórico da conversa e do repositório)
- `/CONTEXTO.md`, `/EQUIPE.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Liste as tarefas executadas **com evidência** (arquivo, data, entrega). Tarefa sem evidência é marcada como "sem registro" e nunca inventada.
2. Tarefa repetida vira skill. Tarefa nova pedida pelo Rodrigo vira skill com "Origem: nova".
3. Cada skill tem nome, quando usar, entrada, passo a passo (com o passo 0 lendo o CONTEXTO e o último registrando o aprendizado), formato de entrega e critério de qualidade.
4. Atualize a `EQUIPE.md` e o `CLAUDE.md`.
5. Valide: frontmatter, skills citadas existem, nenhum fato fora do CONTEXTO.
6. Faça commit na branch de trabalho; nunca na `main` sem o sim do Rodrigo.
7. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Arquivos criados ou alterados · tabela agente → skills · resultado da validação.

## Critério de qualidade
- Nenhuma tarefa inventada.
- Nenhuma skill sem as 6 seções.
- Um fato aparece só no CONTEXTO, nunca copiado em skill.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
