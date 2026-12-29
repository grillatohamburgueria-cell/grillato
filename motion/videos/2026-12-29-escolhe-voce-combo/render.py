"""Nº 10 — Escolhe você. Não, escolhe você (ângulo 10). Número que ancora: Combo Grillato pra 2, R$ 72,90."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from editorial import render, BRANCO, CINZA, LARANJA, X0, X1

def cena(c):
    w, mk, t = c.w, c.mk, c.t
    B, C = w(10), w(14)
    c.cabecalho("Nº 10", "Cardápio Grillato")
    k = c.janela(0, B)                               # A — produto + preço
    if k:
        c.texto((X0, 430), "COMBO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)
        c.texto((X0, 600), "GRILLATO", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)
        c.texto((X0, 770), "PRA 2", "Black", 150, BRANCO, c.ap(w(3)) * k, 40)
        c.pop_esq((X0, 1000), "R$ 72,90", "Black", 170, LARANJA, mk["preco"], k)
    if t >= B:
        a = c.ap(B, .24)
        c.texto((X0, 384), "COMBO GRILLATO PRA 2", "Black", 46, BRANCO, a, 20)
        c.texto((X1, 384), "R$ 72,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")
    k = c.janela(B, C)                               # B — o diálogo do casal
    if k:
        c.texto((X0, 600), "— Escolhe você.", "ExtraBold", 96, BRANCO, c.ap(w(10)) * k, 30)
        c.texto((X0, 760), "— Não,", "ExtraBold", 96, CINZA, c.ap(w(11)) * k, 30)
        c.texto((X0, 880), "escolhe você.", "ExtraBold", 96, BRANCO, c.ap(w(13)) * k, 30)
    k = c.janela(C)                                  # C — a virada + ficha que acumula + CTA
    if k:
        c.pop_esq((X0, 480), "Ninguém", "Black", 150, LARANJA, mk["virada"])
        c.texto((X0, 650), "precisa escolher:", "ExtraBold", 72, BRANCO, c.ap(w(16)), 30)
        y = 790
        for txt, idx in (("2× Da Casa Especial", 21), ("400g de batata", 25), ("1 Coca", 27), ("1 Guaraná", 30)):
            c.linha_ficha(y, txt, None, w(idx), tam=64); y += 124
        c.cta(["Pede", "pelo", "link", "da", "bio"], [31, 32, 33, 34, 35])
    c.rodape()

if __name__ == "__main__":
    render(os.path.dirname(os.path.abspath(__file__)), "escolhe_voce_combo", cena, sys.argv[1] if len(sys.argv) > 1 else "v1")
