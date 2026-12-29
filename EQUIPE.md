# Equipe Grillato: 12 agentes, núcleo de motion e skills

Modo Chefe: o Rodrigo fala só com o **Diretor** (ver `CLAUDE.md`). Todos leem o `CONTEXTO.md` antes de rodar.

Legenda da coluna "Já executou de verdade": ✅ tarefa com entrega registrada nesta conversa ou no repositório · ◐ executada em parte · — sem registro verificável aqui. O PDF cita trabalhos anteriores (por exemplo, "75 em 18 dias" e "1.938 views"), mas eles não estão neste repositório e não foram inventados como histórico.

## Os 12 agentes

| # | Agente (arquivo) | Já executou de verdade | Skills |
|---|---|---|---|
| 1 | **Diretor** (`.claude/agents/diretor.md`) | ✅ perguntas de confirmação antes de produzir (19/12, 21/12, 26/12) · ✅ pacotes de entrega com pendências | `plano-para-aprovacao`, `pacote-de-aprovacao` |
| 2 | **Espião** (`espiao.md`) | — | `monitor-concorrencia` |
| 3 | **Estrategista** (`estrategista.md`) | — (dados do PDF indicam análises fora do repo) | `relatorio-semanal` |
| 4 | **Especialista de Cardápio** (`especialista-cardapio.md`) | — (já existe a skill de plugin `grillato-precificacao-multicanal`) | `precificacao-por-canal`, `revisao-cardapio-digital`, `descricao-item-cardapio` |
| 5 | **Copywriter** (`copywriter.md`) | ✅ carrossel "Pra onde vai o seu pedido?" (19/12) · ✅ legendas do carrossel, do vídeo do Supremo e do aviso | `carrossel-educativo`, `legenda-instagram` |
| 6 | **Editor/Motion** (`editor-motion.md`) | ✅ vídeo do Supremo Duplo (20/12) · ✅ aviso de fim de ano A e B (21–22/12, B aprovada) | `video-sem-cara-de-ia`, `aviso-de-funcionamento` |
| 7 | **Designer** (`designer.md`) | ✅ carrossel 6 slides 1080x1350 (19/12) · ✅ story "de volta" 1080x1920 (26/12) | `arte-story-designer`, `arte-carrossel-feed`, `aviso-de-funcionamento` |
| 8 | **Social Mídia** (`social-midia.md`) | ◐ plano de postagem do carrossel e do Reel definido pelo Rodrigo (19/12) | `plano-de-postagem`, `legenda-instagram` |
| 9 | **Gestor de Reputação** (`gestor-reputacao.md`) | — | `resposta-avaliacao`, `correcao-google` |
| 10 | **Comercial** (`comercial.md`) | — (referência: collab @daia.experimenta) | `proposta-vitrine`, `dm-criador-local` |
| 11 | **TI/Automação** (`ti-automacao.md`) | ✅ montagem da equipe de motion (26/12) e deste upgrade (29/12) · ✅ página de entrada e coletor de visitas no repositório (commits de 26/12, autor anterior) | `auditoria-repositorio`, `montar-equipe-agentes` |
| 12 | **Revisor** (`revisor.md`) | ✅ revisão dos vídeos (preço cortado, margem, pausa) · ✅ checagem do cashback ambíguo com a Keeta | `checagem-de-fatos`, `revisao-frame-a-frame` |

## Núcleo de motion (chamado pelo Editor/Motion)

| Agente | Já executou de verdade | Usado na skill |
|---|---|---|
| Roteirista (`roteirista.md`) | ✅ roteiros do Supremo e do aviso (versões A e B) | `video-sem-cara-de-ia` |
| Designer de cenas (`designer-cenas.md`) | ✅ telas de acumular, calendário riscado, pílulas de canal | `video-sem-cara-de-ia` |
| Voz e som (`voz-som.md`) | ✅ 4 narrações ElevenLabs, pausa medida, mixagem | `video-sem-cara-de-ia` |
| Animador (`animador.md`) | ✅ renders 720x1280 dos 3 vídeos | `video-sem-cara-de-ia` |
| Revisor frame a frame (é o agente 12) | ✅ | `revisao-frame-a-frame` |

## As 22 skills (`.claude/skills/<nome>/SKILL.md` + `APRENDIZADOS.md`)
- **De tarefas já executadas (12):** `plano-para-aprovacao`, `pacote-de-aprovacao`, `checagem-de-fatos`, `revisao-frame-a-frame`, `carrossel-educativo`, `legenda-instagram`, `arte-story-designer`, `arte-carrossel-feed`, `video-sem-cara-de-ia`, `aviso-de-funcionamento`, `plano-de-postagem`, `montar-equipe-agentes`.
- **Novas, pedidas no upgrade (10):** `relatorio-semanal`, `auditoria-repositorio`, `proposta-vitrine`, `dm-criador-local`, `correcao-google`, `revisao-cardapio-digital`, `descricao-item-cardapio`, `resposta-avaliacao`, `monitor-concorrencia`, `precificacao-por-canal`.

## Quem chamar para quê (guia do Diretor)
| Pedido do Rodrigo | Agentes → skills |
|---|---|
| "Faz um vídeo do X" | editor-motion → `video-sem-cara-de-ia` → revisor → copywriter `legenda-instagram` |
| "Story avisando que…" | designer → `aviso-de-funcionamento` / `arte-story-designer` → revisor |
| "Carrossel explicando…" | copywriter `carrossel-educativo` → designer `arte-carrossel-feed` → revisor |
| "Quanto cobro no iFood?" | especialista-cardapio `precificacao-por-canal` → revisor + `/codex:adversarial-review` |
| "Como foi a semana?" | estrategista `relatorio-semanal` (+ espiao `monitor-concorrencia`) |
| "Responde essa avaliação" | gestor-reputacao `resposta-avaliacao` → revisor |
| "Chama a fulana pra collab" | comercial `dm-criador-local` → revisor |
| "Confere o sistema" | ti-automacao `auditoria-repositorio` → `/codex:review` |
