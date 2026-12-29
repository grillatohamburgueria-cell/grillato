---
name: arte-carrossel-feed
description: Transforma o texto aprovado de um carrossel em slides 1080x1350 consistentes (tipografia, cores, contador, rodapé), renderizados em HTML e Playwright ou em Pillow.
---

# Skill: arte-carrossel-feed

**Agente responsável:** `designer` · **Origem:** Executada de verdade: carrossel "Pra onde vai o seu pedido?" (19/12).

## Quando usar
Quando o Copywriter entrega um carrossel aprovado.

## Entrada necessária
- Texto aprovado por slide
- Sugestão visual
- Fotos reais, se houver

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Defina o grid: margem de 96 px, contador "n/N" no topo e @grillato_ofc no rodapé.
2. Uma ideia por slide. O destaque laranja só na palavra que muda o sentido.
3. Renderize todos os slides e gere uma folha de contato.
4. Verifique se algum texto quebra sozinho numa linha (palavra órfã) ou passa da margem; corrija.
5. Use a frase aprovada exatamente como foi aprovada.
6. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
PNGs `slide-1..N.png` 1080x1350 · folha de contato · fonte HTML ou Python.

## Critério de qualidade
- Frases aprovadas sem paráfrase.
- Nenhuma palavra órfã ou cortada.
- Os slides formam uma família visual.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
