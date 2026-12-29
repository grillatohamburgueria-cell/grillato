"""Nº 07 — 400g não é acompanhamento, é prato (ângulo 7). Número que ancora: 400g por R$ 29,90. Sem cortesia."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from editorial import render, fonte, BRANCO, CINZA, LARANJA, X0, X1

def cena(c):
    w, mk, t = c.w, c.mk, c.t
    B, C = w(8), w(18)
    c.cabecalho("Nº 07", "Cardápio Grillato")
    k = c.janela(0, B)
    if k:
        c.texto((X0, 430), "BATATA", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)
        c.texto((X0, 600), "EXTRA", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)
        c.texto((X0, 770), "CROCANTE", "Black", 150, BRANCO, c.ap(w(2)) * k, 40)
        c.pop_esq((X0, 1000), "R$ 29,90", "Black", 170, LARANJA, mk["preco"], k)
    if t >= B:
        a = c.ap(B, .24)
        c.texto((X0, 384), "BATATA EXTRA CROCANTE", "Black", 46, BRANCO, a, 20)
        c.texto((X1, 384), "R$ 29,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")
    k = c.janela(B, C)                               # B — a virada: não é acompanhamento, é prato
    if k:
        c.texto((X0, 470), "400g", "Black", 300, BRANCO, c.ap(w(8)) * k, 45)
        c.texto((X0, 880), "Isso não é", "ExtraBold", 80, CINZA, c.ap(w(12)) * k, 30)
        bb = c.texto((X0, 980), "acompanhamento…", "ExtraBold", 84, BRANCO, c.ap(w(13)) * k, 30)
        if bb and t >= mk["virada"]:
            c.fio(int((bb[1] + bb[3]) / 2), mk["virada"], x0=X0, x1=int(bb[2]), cor=BRANCO, esp=8, a=k)
        c.pop_esq((X0, 1130), "É PRATO.", "Black", 166, LARANJA, mk["virada"], k)
    k = c.janela(C)                                  # C — Arapongas, onde pedir, o que volta + CTA
    if k:
        c.texto((X0, 480), "400g · é prato", "Bold", 40, CINZA, c.ap(C), 14)
        c.texto((X0, 570), "Aqui em Arapongas,", "ExtraBold", 80, BRANCO, c.ap(w(18)), 30)
        c.texto((X0, 680), "pedindo pelo", "ExtraBold", 64, CINZA, c.ap(w(20)), 30)
        c.linha_ficha(780, "Anota Aí", None, w(22), tam=72)
        c.linha_ficha(910, "WhatsApp", None, w(25), tam=72)
        c.texto((X0, 1060), "ainda volta", "ExtraBold", 64, CINZA, c.ap(w(27)), 30)
        c.pop_esq((X0, 1150), "10%", "Black", 170, LARANJA, w(28))
        c.texto((X0 + fonte("Black", 170).getlength("10%") + 30, 1235), "de cashback", "ExtraBold", 72, BRANCO, c.ap(w(32)), 30)
        c.cta(["Pede", "pelo", "link", "da", "bio"], [33, 34, 35, 36, 37])
    c.rodape()

if __name__ == "__main__":
    render(os.path.dirname(os.path.abspath(__file__)), "batata_400g_prato", cena, sys.argv[1] if len(sys.argv) > 1 else "v1")
