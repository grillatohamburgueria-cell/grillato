---
name: pacote-de-aprovacao
description: Monta a entrega única para o Rodrigo aprovar: o que foi feito, quem fez, o que a revisão apontou e corrigiu, arquivos com prompt de refazer e o que precisa do sim dele.
---

# Skill: pacote-de-aprovacao

**Agente responsável:** `diretor` · **Origem:** Executada de verdade: entregas do carrossel, dos vídeos e do story, cada uma com lista do que confirmar.

## Quando usar
No fim de toda tarefa, antes de responder ao Rodrigo.

## Entrada necessária
- Arquivos finais
- Relatórios do revisor (`revisao.md`)
- Resultado do `/codex:review` e do `/codex:adversarial-review` ou a declaração de que estão indisponíveis
- Pendências de fato

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Confirme que existe **APROVADO SEM RESSALVAS** do revisor para cada peça. Sem isso, não monte o pacote: devolva ao responsável.
2. Rode o `/codex:review`. Em decisão de preço, vitrine ou publicação, rode também o `/codex:adversarial-review`. Corrija o que for apontado e rode de novo. Se o Codex não estiver instalado, escreva isso com essas palavras no pacote.
3. Para cada peça de conteúdo, escreva o **prompt de refazer**: um parágrafo que, colado no Claude Code, refaz a peça com os mesmos fatos e regras.
4. Gere `entregas/<AAAA-MM-DD>-<tema>/PACOTE.md` (só texto: a mídia fica fora do git, na pasta do trabalho).
5. Responda ao Rodrigo com o resumo do pacote em linguagem simples e os cards dos arquivos.
6. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
`PACOTE.md` com as seções: **O que foi feito** · **Quem fez** (agente → skill) · **O que a revisão apontou e o que foi corrigido** · **Codex** (rodou / indisponível) · **Arquivos** (caminho de cada um) · **Prompt de refazer** · **Preciso do seu sim para** (lista de ações, cada uma separada) · **Pendências de fato**.

## Critério de qualidade
- Cada ação que depende do Rodrigo aparece separada: publicar, enviar, gastar.
- Nenhum "pronto para publicar" sem dizer que publicar depende dele.
- Os caminhos dos arquivos estão completos.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
