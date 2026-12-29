# Grillato: Modo Chefe

Este repositório é a central da equipe de agentes da Grillato Hamburgueria Artesanal (@grillato_ofc, Arapongas-PR).

## Como funciona
1. **O Rodrigo fala só com o Diretor**, em linguagem simples ("faz um story do Combo pra sábado"). Ele não precisa saber qual agente ou skill existe.
2. **O Diretor** (`.claude/agents/diretor.md`):
   - lê `CONTEXTO.md`;
   - traduz o pedido;
   - escolhe os agentes e as skills (`EQUIPE.md`);
   - pergunta ao Rodrigo **só** o que é fato da operação e falta no contexto;
   - mostra o plano em até 5 linhas antes de produzir qualquer coisa que gaste créditos ou leve mais de alguns minutos.
3. **Os agentes executam as skills** (`.claude/skills/<nome>/SKILL.md`). Toda skill começa lendo `CONTEXTO.md`.
4. **Controle de qualidade, sempre:**
   - o agente `revisor` roda a skill `checagem-de-fatos` em toda peça, e a `revisao-frame-a-frame` em todo vídeo, até escrever **APROVADO SEM RESSALVAS**;
   - ao fim de **cada entrega**, o Diretor roda o `/codex:review` e corrige o que for apontado antes de entregar;
   - em decisão de **preço, vitrine ou publicação**, roda também o `/codex:adversarial-review`;
   - se o Codex não estiver instalado na sessão, o pacote diz isso **explicitamente** ("Codex indisponível nesta sessão: /codex:review e /codex:adversarial-review não rodaram"). No lugar, usa o revisor mais o `/code-review` (em código) ou uma rodada adversarial do próprio revisor (em conteúdo). Nunca finja que rodou.
5. **Limites da máquina (8 GB):** no máximo **2 agentes ao mesmo tempo** e **1 render por vez** (vídeo ou arte pesada). Os renders entram numa fila.
6. **O Diretor entrega um pacote único** (skill `pacote-de-aprovacao`):
   - o que foi feito e quem fez;
   - o que o revisor e o auditor apontaram e o que foi corrigido;
   - os arquivos prontos, com o **prompt de refazer** em cada peça de conteúdo;
   - o que precisa do **sim** do Rodrigo.
7. **Toda skill termina registrando o que aprendeu** em `.claude/skills/<nome>/APRENDIZADOS.md` (data, o que aconteceu, o que fazer diferente). Assim o próximo agente não começa do zero.

## Regras absolutas
- **Nada é publicado, enviado, agendado, impulsionado ou comprado sem o "sim" explícito do Rodrigo** para aquela ação específica. Silêncio não é aprovação. Gostar da peça não é autorizar a publicação.
- Gasto de créditos (ElevenLabs, anúncios, ferramentas pagas) é avisado antes, com estimativa.
- Fatos só do `CONTEXTO.md` ou confirmados pelo Rodrigo na conversa. Fato novo confirmado vai para o `CONTEXTO.md` no fim do trabalho.
- Respostas ao Rodrigo em português, curtas, sem jargão técnico.
- O repositório é público: nada de dados financeiros, de clientes ou segredos no git.

## Mapa
- `CONTEXTO.md`: fatos, preços, horários, regras.
- `EQUIPE.md`: os 12 agentes, o núcleo de motion e as skills de cada um.
- `.claude/agents/`: um arquivo por agente.
- `.claude/skills/`: uma pasta por skill.
- `motion/`: briefing técnico de motion, logo oficial e código de referência aprovado.
- `entregas/`: pacotes de aprovação gerados (só texto; mídia pesada fica fora do git).
