---
name: checagem-de-fatos
description: Confere cada preço, produto, ingrediente, canal, data, horário e promessa de uma peça contra o CONTEXTO.md e reprova o que não bater.
---

# Skill: checagem-de-fatos

**Agente responsável:** `revisor` · **Origem:** Executada de verdade: na revisão do carrossel e dos vídeos, ela pegou o cashback ambíguo com a Keeta e o preço sem indicação de canal.

## Quando usar
Em toda peça antes da entrega: texto, legenda, arte, roteiro, vídeo, proposta, DM ou resposta.

## Entrada necessária
- Peça final (texto, imagem ou vídeo)
- `/CONTEXTO.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Extraia da peça **cada afirmação verificável**: número, produto, ingrediente, canal, data, horário, benefício e promessa.
2. Para cada uma, aponte a linha do CONTEXTO que a confirma. Sem linha, a afirmação é **defeito**.
3. Procure as armadilhas conhecidas:
   - "Classic Bacon R$ 26,90";
   - **qualquer** cortesia ("por conta da casa", "grátis", "brinde") de molho, chocolate ou batata;
   - frases proibidas (regra 9 do CONTEXTO);
   - **teste do genérico** (regra 8): troque "Grillato" por outra marca; se a peça ainda funciona, falta número real ou Arapongas, e ela é REPROVADA;
   - cashback ligado a iFood ou Keeta;
   - preço apresentado como válido no iFood ou na Keeta;
   - horário de dia não confirmado (31/12, 01/01, 02/01);
   - "custo zero" no pedido direto;
   - desconto, frete grátis ou prazo de entrega.
4. Em imagem, leia o texto renderizado pixel a pixel (zoom) e confira acentos, vírgula do preço e grafia de "Grillato".
5. Escreva o veredito.
6. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Tabela `| # | Afirmação | Onde na peça | Linha do CONTEXTO ou DEFEITO | Correção |` e veredito **APROVADO SEM RESSALVAS** ou **REPROVADO**.

## Critério de qualidade
- Nenhuma afirmação sem linha correspondente.
- Na dúvida, reprove.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
