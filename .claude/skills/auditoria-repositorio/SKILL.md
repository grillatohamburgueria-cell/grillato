---
name: auditoria-repositorio
description: Audita o repositório da Grillato (site de entrada, privacidade, estrutura de agentes e skills, segurança de repositório público, branches) e entrega relatório com achados por gravidade e correções propostas, sem alterar nada sem aprovação.
---

# Skill: auditoria-repositorio

**Agente responsável:** `ti-automacao` · **Origem:** Nova: sem execução registrada ainda.

## Quando usar
Mensalmente, antes de mudar o site ou automações, ou quando o Rodrigo pedir para "dar uma olhada no sistema".

## Entrada necessária
- Repositório clonado
- Acesso de leitura ao GitHub (`gh api`)
- `/CONTEXTO.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. **Inventário:** `git status`, branches local e remota, últimos commits, lista de arquivos.
2. **GitHub:** visibilidade (público ou privado), Pages ativo, branch padrão e diferença entre a `main` e as branches de trabalho.
3. **Segredos:** procure chaves, tokens, senhas, CPF, telefones de cliente e planilhas: `git grep -nE "(api[_-]?key|token|secret|senha|password|BEGIN .*PRIVATE)"` e também no histórico (`git log -p`).
4. **Site:** leia `index.html` e `privacidade.html`. Confira se o link do cardápio está certo, se o redirecionamento funciona sem JavaScript, se o coletor está ativo e se a política descreve exatamente o que o código coleta.
5. **Teste real:** abra o site local no Chromium (Playwright), simule `?o=insta` e confirme que o destino é o Anota Aí. Abra também a `privacidade.html`.
6. **Equipe:** cada agente em `.claude/agents` tem frontmatter válido; cada skill citada por um agente existe; cada skill tem as 6 seções e começa lendo o CONTEXTO.
7. **Coerência de fatos:** procure no repositório preços e afirmações que contradigam o CONTEXTO (ex.: cortesia "em todo pedido").
8. Classifique os achados (Alta, Média, Baixa) com evidência (arquivo:linha) e a correção proposta. **Não corrija nada** que mude o site ou a `main` sem o sim do Rodrigo; correções de documentação na branch de trabalho podem ser feitas e listadas.
9. Rode o `/codex:review` no relatório e nas correções feitas, ou declare que está indisponível. O revisor roda `checagem-de-fatos`.
10. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
`entregas/<data>-auditoria-repositorio/RELATORIO.md`: resumo em 5 linhas para o Rodrigo · tabela `| # | Gravidade | Achado | Evidência | Correção proposta | Precisa do sim? |` · checklist executado · resultado dos testes.

## Critério de qualidade
- Todo achado tem evidência reproduzível.
- Nenhuma alteração no site publicado sem aprovação.
- Nada sensível copiado para o relatório (se encontrar segredo, diga onde está, sem colar o valor).
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
