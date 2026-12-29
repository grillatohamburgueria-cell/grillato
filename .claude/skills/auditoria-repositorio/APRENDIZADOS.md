# Aprendizados: auditoria-repositorio

Cada execução acrescenta uma linha: data, o que aconteceu, o que fazer diferente.

- 2026-12-29 · Auditoria de 3 repositórios de terceiros antes de instalar (Remotion Skills, LottieFiles motion-design-skill, motionmaxxing). Parecer em `entregas/2026-12-29-auditoria-repos-animacao/PARECER.md`.
  - Deu certo: `git clone --depth 1` em pasta vazia por repositório; varredura com script próprio rodando com `python3 -I` fora da pasta (unicode invisível, base64 decodificado, comentários HTML, texto dentro de binários); grep por categoria (instrução ao modelo, rede, arquivos sensíveis, instaladores); comparar o código de terceiros (GSAP, three.js, opentype) byte a byte com o tarball oficial do npm.
  - Quase deu errado: `gh api repos/<dono>/<repo>` é bloqueado nesta sessão. Use `gh api search/repositories?q=repo:dono/nome` para confirmar dono e licença. A busca também revelou cópias com o mesmo nome (uma só com binário brew): sempre confirme o dono antes de clonar.
  - Lição: o risco real costuma não ser malícia, e sim comportamento operacional. Exemplos desta vez: leitura genérica de `api_key` num `.env` e envio a terceiro, gasto de créditos sem perguntar, disparo de outro agente com escrita, "não pare para perguntar". Esses pontos conflitam com o Modo Chefe. Leia os `SKILL.md` procurando conflito com o CONTEXTO, não só código.
  - Próxima vez: transformar em checklist fixo da skill (dono confirmado, commit fixado, escopo projeto e não usuário, licença vs. tamanho da empresa, gasto/compra, MCP novo).
- 2026-12-29 (revisão 2 do parecer) · O revisor reprovou com 11 itens. Lições:
  - Nunca escreva "não tem malware": escreva "não encontrei" e declare a cobertura por tipo de arquivo (lido por inteiro, em trechos, só por varredura). Conte por sha256, porque repositórios gerados repetem arquivos.
  - Um veredito por repositório, coerente com a conclusão.
  - Todo número (estrelas, datas, limites) precisa de fonte com arquivo:linha ou com a resposta da API.
  - Antes de comparar com "o nosso padrão", leia a versão atual do `motion/BRIEF.md` e do CONTEXTO. Eles mudam no mesmo dia.
  - Na lista de hosts, inclua os serviços acionados por CLI (ex.: `codex exec`).
