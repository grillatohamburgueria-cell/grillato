"""Nº 03 — Lanche da virada / Faz a conta (ângulo 3). Número que ancora: Combo pra 2 R$ 72,90 → R$ 7,29 de cashback.
Datas: só terça 29 e quarta 30/12, 18h30–22h (confirmadas). Não cita 31/12, 01/01 nem 02/01. Vale só se publicado até 29/12."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib"))
from editorial import render, fonte, BRANCO, CINZA, LARANJA, X0, X1

def cena(c):
    w, mk, t = c.w, c.mk, c.t
    B, C = w(15), w(33)
    c.cabecalho("Nº 03", "Cardápio Grillato")
    k = c.janela(0, B)                               # A — produto + preço + "pra fechar o ano"
    if k:
        c.texto((X0, 430), "COMBO", "Black", 150, BRANCO, c.ap(w(0)) * k, 40)
        c.texto((X0, 600), "GRILLATO", "Black", 150, BRANCO, c.ap(w(1)) * k, 40)
        c.texto((X0, 770), "PRA 2", "Black", 150, BRANCO, c.ap(w(3)) * k, 40)
        c.pop_esq((X0, 1000), "R$ 72,90", "Black", 170, LARANJA, mk["preco"], k)
        c.texto((X0, 1240), "pra fechar o ano.", "ExtraBold", 72, CINZA, c.ap(w(12)) * k, 30)
    if t >= B:
        a = c.ap(B, .24)
        c.texto((X0, 384), "COMBO GRILLATO PRA 2", "Black", 46, BRANCO, a, 20)
        c.texto((X1, 384), "R$ 72,90", "ExtraBold", 46, BRANCO, a, 20, anchor="ra")
        c.texto((X0, 450), "pra fechar o ano", "Bold", 40, CINZA, a, 14)   # continua visível depois da troca
    k = c.janela(B, C)                               # B — faz a conta: 10% de 72,90 = 7,29
    if k:
        c.texto((X0, 540), "Faz a conta:", "ExtraBold", 96, BRANCO, c.ap(w(15)) * k, 30)
        c.texto((X0, 680), "pedindo pelo Anota Aí", "Bold", 48, CINZA, c.ap(w(19)) * k, 20)
        c.texto((X0, 744), "ou pelo WhatsApp,", "Bold", 48, CINZA, c.ap(w(22)) * k, 20)
        c.fio(830, w(23), a=k)
        c.texto((X0, 870), "voltam", "ExtraBold", 96, BRANCO, c.ap(w(23)) * k, 30)
        c.pop_esq((X0, 1000), "R$ 7,29", "Black", 200, LARANJA, mk["virada"], k)
        c.texto((X0, 1250), "de cashback.", "ExtraBold", 96, BRANCO, c.ap(w(30)) * k, 30)
    k = c.janela(C)                                  # C — quando: só os dias confirmados + CTA
    if k:
        c.texto((X0, 520), "R$ 7,29 de cashback no Anota Aí e WhatsApp", "Bold", 36, CINZA, c.ap(C), 14)
        c.texto((X0, 600), "A gente abre", "ExtraBold", 96, BRANCO, c.ap(w(33)), 30)
        f = fonte("ExtraBold", 60); xd = X0 + f.getlength("Quarta  ")   # coluna das datas alinhada
        for y, dia, k_dia, data, k_data in ((760, "Terça", 34, "29/12", 40), (890, "Quarta", 36, "30/12", 42)):
            c.texto((X0, y), dia, "ExtraBold", 60, BRANCO, c.ap(w(k_dia)), 20)
            c.texto((xd, y), data, "ExtraBold", 60, CINZA, c.ap(w(k_data)), 20)
            c.texto((X1, y), "18h30–22h", "ExtraBold", 60, BRANCO, c.ap(w(50)), 20, anchor="ra")
            c.fio(y + 86, w(k_dia))
        c.cta(["Pede", "pelo", "link", "da", "bio"], [51, 52, 53, 54, 55])
    c.rodape()

if __name__ == "__main__":
    render(os.path.dirname(os.path.abspath(__file__)), "combo_virada", cena, sys.argv[1] if len(sys.argv) > 1 else "v1")
