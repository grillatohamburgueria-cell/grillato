"""Nº 08 — Você não conta burger, você conta mensagem (ângulo 8). Fecho com Supremo Duplo R$ 42,90.
"20 mensagens" é figura de linguagem: está na lista de aprovação do Rodrigo."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from editorial import render, BRANCO, CINZA, LARANJA, X0, X1

def cena(c):
    w, mk, t = c.w, c.mk, c.t
    B, C, D = w(11), w(17), w(34)
    c.cabecalho("Nº 08", "Cardápio Grillato")
    k = c.janela(0, B)
    if k:
        c.texto((X0, 430), "GRILLATO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)
        c.texto((X0, 600), "SUPREMO", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)
        c.texto((X0, 770), "DUPLO", "Black", 150, BRANCO, c.ap(w(2)) * k, 40)
        c.pop_esq((X0, 1000), "R$ 42,90", "Black", 170, LARANJA, mk["preco"], k)
    h = c.janela(B, D)                               # resumo do produto entre B e D
    if h:
        a = c.ap(B, .24) * h
        c.texto((X0, 384), "GRILLATO SUPREMO DUPLO", "Black", 46, BRANCO, a, 20)
        c.texto((X1, 384), "R$ 42,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")
    k = c.janela(B, C)                               # B — o problema: 20 mensagens (riscado)
    if k:
        c.texto((X0, 520), "Pedir não precisa de", "ExtraBold", 80, CINZA, c.ap(w(11)) * k, 30)
        bb = c.texto((X0, 640), "20", "Black", 330, BRANCO, c.ap(w(12)) * k, 45)
        c.texto((X0, 1000), "mensagens.", "Black", 130, BRANCO, c.ap(w(13)) * k, 40)
        if bb and t >= w(13) + .3:
            c.fio(int((bb[1] + bb[3]) / 2), w(13) + .3, x0=X0, x1=int(bb[2]) + 20, cor=CINZA, esp=10, a=k)
    k = c.janela(C, D)                               # C — a virada: o pedido sai pronto
    if k:
        c.texto((X0, 480), "No link da bio,", "ExtraBold", 80, BRANCO, c.ap(w(17)) * k, 30)
        c.texto((X0, 580), "o pedido sai", "ExtraBold", 80, CINZA, c.ap(w(20)) * k, 30)
        c.pop_esq((X0, 690), "PRONTO.", "Black", 166, LARANJA, mk["virada"], k)
        c.linha_ficha(960, "1 · Escolhe", None, w(22), a=k, tam=64)
        c.linha_ficha(1080, "2 · Confirma", None, w(23), a=k, tam=64)
        c.linha_ficha(1200, "3 · Volta", "10% de cashback", w(26), w(31), a=k, tam=64)
    k = c.janela(D)                                  # D — fecho com o Supremo Duplo
    if k:
        c.texto((X0, 470), "escolhe · confirma · 10% de cashback", "Bold", 40, CINZA, c.ap(D, .24), 14)
        c.texto((X0, 560), "Delivery em Arapongas.", "ExtraBold", 72, BRANCO, c.ap(w(34)), 30)
        c.pop_esq((X0, 720), "SUPREMO", "Black", 150, BRANCO, w(35))
        c.pop_esq((X0, 890), "DUPLO", "Black", 150, BRANCO, w(36))
        c.pop_esq((X0, 1110), "R$ 42,90", "Black", 150, LARANJA, w(36))
        c.cta(["Pelo", "link", "da", "bio"], [37, 38, 39, 40])
    c.rodape()

if __name__ == "__main__":
    render(os.path.dirname(os.path.abspath(__file__)), "cardapio_supremo", cena, sys.argv[1] if len(sys.argv) > 1 else "v1")
