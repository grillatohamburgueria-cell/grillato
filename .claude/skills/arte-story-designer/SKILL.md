---
name: arte-story-designer
description: Cria uma arte de story 1080x1920 em código (Python + Pillow), com a logo oficial, hierarquia definida pelo Rodrigo, margem segura medida e conferência visual final.
---

# Skill: arte-story-designer

**Agente responsável:** `designer` · **Origem:** Executada de verdade: story "Hoje a gente está de volta" (26/12). A primeira versão usou a logo antiga do Drive, e o Rodrigo mandou a oficial.

## Quando usar
Para todo story estático: aviso, volta, produto, horário.

## Entrada necessária
- Textos na ordem e hierarquia pedidas
- Cores de cada linha
- Logo oficial `motion/assets/logo_grillato_oficial.jpg`
- Fundo desejado

## Passo a passo
0. **Leia `/CONTEXTO.md` inteiro.** Anote quais fatos esta tarefa vai usar. Se precisar de um fato que não está lá (preço, data, horário, ingrediente, canal), pare e devolva ao Diretor uma pergunta objetiva para o Rodrigo.
1. Monte o fundo: preto chapado, com grão discreto. Sem gradiente com texto empilhado, sem botão em formato de pílula, sem foto de burger gerada (regra 10). Layout editorial: fios, ficha, tipografia forte.
2. Logo: recorte só as bordas pretas, escale proporcionalmente e aplique por mistura "screen" sobre fundo escuro. Nunca redimensione só um eixo.
3. Texto: Inter (Black, ExtraBold, Bold), centralizado, na ordem pedida.
4. **Meça cada linha** com `textbbox`: tudo em x 90–990 e y 220–1700. O topo é a faixa do nome do perfil e o rodapé é a barra de resposta. Se não couber, reduza o tamanho ou o espaçamento, nunca a margem.
5. Garanta que o fundo decorativo (brasas) não passe por cima do texto.
6. Salve o PNG e **olhe a arte inteira** e um zoom do bloco de texto.
7. Rode `checagem-de-fatos`.
8. **Último passo: registre o aprendizado.** Acrescente ao `APRENDIZADOS.md` desta skill: data, o que foi feito, o que deu errado ou quase deu, e o que fazer diferente da próxima vez. Se não houve nada novo, escreva "sem novidade".

## Formato de entrega
PNG 1080x1920 · lista de caixas de texto com OK/FORA · script `story.py` reutilizável · prompt de refazer.

## Critério de qualidade
- Nenhum texto fora da área segura.
- A logo está idêntica à original, só escalada.
- Uma família de fonte.
- Preço e canais exatamente como no CONTEXTO.
- Passou na `checagem-de-fatos` do revisor (APROVADO SEM RESSALVAS).
- O passo de aprendizado foi registrado.

> Nada desta skill é publicado, enviado, agendado ou comprado. A entrega vai para o Diretor, que monta o pacote de aprovação do Rodrigo.
