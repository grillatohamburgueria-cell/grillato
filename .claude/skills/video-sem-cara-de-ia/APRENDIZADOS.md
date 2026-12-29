# Aprendizados: video-sem-cara-de-ia

Cada execução acrescenta uma linha: data, o que aconteceu, o que fazer diferente.

- 21/12: a primeira narração tinha 22,6 s. Corte o texto antes de gerar; cada geração custa cerca de 230 a 320 créditos.
- 22/12: o Rodrigo preferiu o roteiro "notícia primeiro" (folga) com a estética de acumular do modelo do produto. Numa tensão entre gancho e estilo, ofereça as duas versões.
- 20/12: o vídeo do Drive tinha mais de 10 MB e não baixou pelo conector. Peça um trecho curto ao Rodrigo.
- 29/12: o "Prompt novo" trocou o visual: pílula, botão e gradiente estão proibidos. Criado o motor `motion/lib/editorial.py`.
- 29/12: o pop centralizado vazava pela margem esquerda; agora ele cresce da borda esquerda. Medir com a escala máxima.
- 29/12: linha com várias palavras ("Dupla maionese especial", "PRA 2") aparecia na 1ª palavra, antes da voz terminar. Regra nova: entra na última palavra. Título do cabeçalho neutro.
- 29/12: "Crocante..." com reticências arrastou a voz e o preço caiu em 2,45 s. Use vírgula no nome do produto e deixe a pausa para o pipeline.
- 29/12: o ElevenLabs recusa a 5ª geração simultânea ("free generations busy"). Mande no máximo 4 por vez.
