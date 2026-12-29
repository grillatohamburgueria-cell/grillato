---
name: revisao-cardapio-digital
description: Confere o cardápio publicado (Anota Aí, e iFood ou Keeta se o Rodrigo mandar print ou link) contra o CONTEXTO: nome, preço, descrição, gramatura, fotos e categorias. Lista divergências; não altera nada.
---

# Skill: revisao-cardapio-digital

**Agente responsável:** `especialista-cardapio` · **Origem:** Sem execução registrada nesta conversa.

## Quando usar
Depois de mudança de preço ou item, antes de campanha, ou mensalmente.

## Entrada necessária
- Link público do Anota Aí (`https://pedido.anota.ai/loja/grillato-hamburgueria`) ou prints dos apps
- `/CONTEXTO.md`

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Abra o cardápio público (Playwright, só leitura) ou leia os prints.
2. Para cada item do CONTEXTO, confira o nome exato, o preço e a descrição.
3. Aponte os itens do cardápio que **não** estão no CONTEXTO (fato novo a confirmar) e os do CONTEXTO que não aparecem no cardápio.
4. Confira a grafia, o "Classic Bacon" proibido e se as descrições prometem algo não confirmado (qualquer cortesia, desconto, prazo).
5. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
Tabela `| Item | No cardápio | No CONTEXTO | Divergência | Sugestão |` e lista de fatos novos para o Rodrigo confirmar.

## Critério de qualidade
- Nenhuma alteração feita no cardápio.
- Toda divergência com print ou trecho como evidência.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
