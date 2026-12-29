"""Nº 01 — O Tropical que não tem abacaxi (ângulo 1). Número que ancora: 75 pedidos em 18 dias · R$ 26,90."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from editorial import render, BRANCO, CINZA, LARANJA, X0, X1

def cena(c):
    w, mk, t = c.w, c.mk, c.t
    B, C, D = w(8), w(13), w(24)                     # cada tela começa na palavra do seu 1º elemento
    c.cabecalho("Nº 01", "Cardápio Grillato")
    k = c.janela(0, B)                               # A — produto + preço
    if k:
        c.texto((X0, 430), "GRILLATO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)
        c.texto((X0, 600), "TROPICAL", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)
        c.pop_esq((X0, 830), "R$ 26,90", "Black", 170, LARANJA, mk["preco"], k)
    if t >= B:                                       # resumo do produto (entra com fade)
        a = c.ap(B, .24)
        c.texto((X0, 380), "GRILLATO TROPICAL", "Black", 56, BRANCO, a, 20)
        c.texto((X1, 380), "R$ 26,90", "ExtraBold", 56, BRANCO, a, 20, anchor="ra")
    k = c.janela(B, C)                               # B — a virada: não tem abacaxi
    if k:
        c.pop_esq((X0, 560), "NÃO", "Black", 240, LARANJA, mk["virada"], k)
        c.texto((X0, 840), "tem", "Black", 150, BRANCO, c.ap(w(10)) * k, 40)
        c.texto((X0, 1000), "abacaxi.", "Black", 150, BRANCO, c.ap(w(11)) * k, 40)
    k = c.janela(C, D)                               # C — o que tem (ficha que acumula)
    if k:
        c.texto((X0, 470), "sem abacaxi · o que vai:", "Bold", 40, CINZA, c.ap(C) * k, 14)
        y = 570
        for txt, idx in (("Cheddar", 13), ("Bacon", 14), ("Dupla maionese especial", 18), ("100g de batata", 23)):
            c.linha_ficha(y, txt, None, w(idx), a=k, tam=72); y += 190
    k = c.janela(D)                                  # D — o número real + Arapongas + CTA
    if k:
        c.texto((X0, 470), "o mais pedido da casa", "Bold", 40, CINZA, c.ap(D), 14)
        c.pop_esq((X0, 560), "75", "Black", 330, LARANJA, w(24))
        c.texto((X0, 900), "pedidos", "ExtraBold", 96, BRANCO, c.ap(w(27)), 30)
        c.texto((X0, 1010), "em 18 dias,", "ExtraBold", 96, BRANCO, c.ap(w(30)), 30)
        c.texto((X0, 1130), "aqui em Arapongas.", "ExtraBold", 72, CINZA, c.ap(w(33)), 30)
        c.cta(["Pede", "pelo", "link", "da", "bio"], [34, 35, 36, 37, 38])
    c.rodape()

if __name__ == "__main__":
    render(os.path.dirname(os.path.abspath(__file__)), "tropical_sem_abacaxi", cena, sys.argv[1] if len(sys.argv) > 1 else "v1")
