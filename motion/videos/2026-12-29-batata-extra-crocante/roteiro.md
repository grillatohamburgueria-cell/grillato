> **SUBSTITUÍDO** em 29/12 por `../2026-12-29-batata-400g-prato/` (ângulo 7, sem cortesia, padrão editorial). Esta pasta fica só como histórico do teste do upgrade.

# Roteiro: Batata Extra Crocante 400g (teste do upgrade, 29/12/2026)

**Skill:** `video-sem-cara-de-ia` · **Agentes:** roteirista, designer-cenas, voz-som, animador, revisor · **Status:** aguardando aprovação do Rodrigo. Nada publicado.

| # | Fala (como soa) | Versão para a voz | Destaque | Efeito |
|---|---|---|---|---|
| 1 | Batata Extra Crocante… R$ 29,90. | "Batata Extra Crocante... vinte e nove e noventa." | preço | ding no preço |
| 2 | São 400 gramas. | "São quatrocentos gramas." | — | — |
| 3 | Dá pra dividir… ou não. | "Dá pra dividir... ou não." | "ou não" (virada: muda o sentido) | ding na virada |
| 4 | E pedindo pelo Anota Aí ou pelo WhatsApp, ainda volta 10% de cashback. | "E pedindo pelo Anota Aí ou pelo WhatsApp, ainda volta dez por cento de cashback." | "10%" | — |
| 5 | Pede pelo link da bio! | "Pede pelo link da bio!" | — (botão branco) | ding no CTA |

**Duração:** 36 palavras; voz de 12,7 s a 1,05× + 0,5 s de pausa + 0,8 s de cauda = **13,2 s**.

**Fatos usados (CONTEXTO.md):**
- Batata Extra Crocante 400g, R$ 29,90 (tabela de fatos);
- cashback de 10% no Anota Aí e no WhatsApp (tabela de fatos);
- Anota Aí é o link da bio (canais de pedido).

**Não usado de propósito:**
- cortesia: não existe (CONTEXTO, regra 1);
- preço no iFood ou na Keeta (regra 4);
- ingredientes ou textura além do nome do produto (regra 7);
- horário (31/12 a 02/01 pendentes).

"Dá pra dividir… ou não" é tom, não promessa: reaproveita a linha "Pra dividir sem briga. Ou não." do story de 26/12.

## Prompt de refazer
> Diretor, rode a skill `video-sem-cara-de-ia` para a Batata Extra Crocante 400g, R$ 29,90, com o roteiro de `motion/videos/2026-12-29-batata-extra-crocante/roteiro.md`. Reaproveite `audio/voz.mp3` e `audio/palavras.json` sem gerar voz nova. Rode `python3 motion/lib/audio_pipeline.py <pasta> --preco 3 --virada 14 --cta 31` e depois `python3 render.py vN`. Revisor até APROVADO SEM RESSALVAS. Não publique.
