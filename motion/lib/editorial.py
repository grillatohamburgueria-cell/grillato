"""Motor editorial da Grillato (1080x1920) — sem gradiente, sem pílula, sem template.

Linguagem visual:
- fundo chapado `#0f0c0b` com grão de filme leve;
- cabeçalho de revista ("GRILLATO · ARAPONGAS" + número do ângulo) com fio fino;
- tipografia Inter grande, alinhada à esquerda, uma família só;
- listas em formato de ficha (fios finos entre linhas);
- CTA como linha sublinhada (não é botão), no rodapé.

Cada vídeo escreve uma função `cena(c)` que desenha o frame usando os auxiliares de `Canvas`.
"""
import json, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PRETO = (15, 12, 11); BRANCO = (244, 236, 230); CINZA = (150, 136, 126); FIO = (58, 48, 43); LARANJA = (255, 106, 26)
X0, X1 = 96, 984  # área útil
_FONTES = {}
def fonte(peso, tam):
    k = (peso, tam)
    if k not in _FONTES: _FONTES[k] = ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{peso}.otf", tam)
    return _FONTES[k]
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

class Canvas:
    def __init__(self, img, t, tempos, caixas, i):
        self.img, self.t, self.T, self.caixas, self.i = img, t, tempos, caixas, i
        self.mk = tempos["marcas"]
    def w(self, k):  # início da palavra k
        return self.T["palavras"][k]["ini"]
    def ap(self, t0, d=0.18):
        if t0 <= 0.0: return 1.0   # o 1º elemento já está no 1º frame (capa do Reel)
        return ease((self.t - t0) / d)
    def saida(self, t_fim, d=0.18): return 1 - ease((self.t - (t_fim - d)) / d)
    def janela(self, ini, fim=None, d=0.14):
        """Visibilidade de uma tela: 0 antes de `ini`; 1 até `fim`; depois de `fim`, cai a 0 em `d` s.
        A tela seguinte começa em `fim` (o 1º elemento dela entra na mesma hora), então as duas
        se cruzam por `d` segundos e nunca há quadro vazio."""
        if self.t < ini: return 0.0
        if fim is None or self.t < fim: return 1.0
        return 1 - ease((self.t - fim) / d)

    def texto(self, xy, s, peso, tam, cor=BRANCO, a=1.0, dy=30, anchor="la"):
        if a <= 0: return None
        f = fonte(peso, tam); lay = Image.new("RGBA", self.img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        pos = (xy[0], xy[1] + (1 - a) * dy)
        d.text(pos, s, font=f, fill=cor + (int(255 * a),), anchor=anchor)
        bb = d.textbbox(pos, s, font=f, anchor=anchor); self.caixas.append((self.i, s, bb))
        self.img.alpha_composite(lay); return bb

    def pop(self, centro, s, peso, tam, cor, t0, a=1.0, esq=None):
        """Entrada com escala 1,14→1 (preço/virada). Totalmente opaco desde o 1º frame.
        Com esq=x, a borda esquerda do texto fica presa em x (cresce só para a direita)."""
        if self.t < t0 or a <= 0: return
        p = (self.t - t0) / 0.22; sc = 1.14 - 0.14 * ease(p) if p < 1 else 1.0
        f = fonte(peso, tam); bb = f.getbbox(s); tw, th = bb[2] - bb[0] + 20, bb[3] + 20
        t = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); ImageDraw.Draw(t).text((10 - bb[0], 0), s, font=f, fill=cor + (int(255 * a),))
        t = t.resize((max(1, int(tw * sc)), max(1, int(th * sc))), Image.LANCZOS)
        x0 = int(esq - 10 * sc) if esq is not None else int(centro[0] - t.width / 2)
        y0 = int(centro[1] - t.height / 2)
        self.caixas.append((self.i, s, (x0 + 10 * sc, y0, x0 + t.width - 10 * sc, y0 + t.height))); self.img.alpha_composite(t, (x0, y0))

    def pop_esq(self, xy, s, peso, tam, cor, t0, a=1.0):
        """Como pop(), mas alinhado à esquerda em xy (topo-esquerda do texto final)."""
        f = fonte(peso, tam); bb = f.getbbox(s)
        self.pop((0, xy[1] + (bb[3]) / 2), s, peso, tam, cor, t0, a, esq=xy[0])

    def fio(self, y, t0=None, x0=X0, x1=X1, cor=FIO, esp=2, a=1.0):
        """Fio fino que 'desenha' da esquerda para a direita em 0,3 s."""
        if a <= 0: return
        k = 1.0 if t0 is None else ease((self.t - t0) / 0.3)
        if k <= 0: return
        lay = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).rectangle((x0, y, x0 + (x1 - x0) * k, y + esp - 1), fill=cor + (int(255 * a),))
        self.img.alpha_composite(lay)

    def linha_ficha(self, y, rotulo, valor, t_rot, t_val=None, a=1.0, cor_val=BRANCO, tam=60):
        """Linha de ficha: rótulo à esquerda, valor à direita, fio embaixo."""
        self.texto((X0, y), rotulo, "ExtraBold", tam, BRANCO, self.ap(t_rot) * a, 20)
        if valor: self.texto((X1, y), valor, "ExtraBold", tam, cor_val, self.ap(t_val if t_val is not None else t_rot) * a, 20, anchor="ra")
        self.fio(y + tam + 26, t_rot, a=a)

    def cabecalho(self, numero, titulo):
        self.texto((X0, 236), "GRILLATO · ARAPONGAS", "Bold", 30, CINZA, 1, 0)
        self.texto((X1, 236), numero, "Bold", 30, CINZA, 1, 0, anchor="ra")
        self.fio(284)
        self.texto((X0, 306), titulo, "Bold", 30, CINZA, 1, 0)

    def cta(self, palavras, idx, y=1430):
        """CTA sublinhado (não é botão). Cada palavra entra com a voz; o fio sublinha ao final."""
        f = fonte("Black", 72); x = X0
        for s, k in zip(palavras, idx):
            if self.t >= self.w(k): self.texto((x, y), s, "Black", 72, BRANCO, 1, 0)
            x += f.getlength(s + " ")
        if self.t >= self.w(idx[0]):
            self.fio(y + 92, self.w(idx[-1]), x0=X0, x1=min(X1, X0 + f.getlength(" ".join(palavras))), cor=BRANCO, esp=6)  # sublinhado branco: o laranja fica só para preço/virada

    def rodape(self):
        self.texto((X0, 1548), "@grillato_ofc", "Bold", 32, CINZA, 1, 0)
        self.texto((X1, 1548), "preços do Anota Aí e WhatsApp · Arapongas", "Bold", 28, CINZA, 1, 0, anchor="ra")

def render(pasta, nome, cena, versao="v1", crf=21):
    T = json.load(open(os.path.join(pasta, "tempos.json"))); total = T["duracao"]
    out = os.path.join(pasta, f"grillato_{nome}_{versao}.mp4"); caixas = []
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", os.path.join(pasta, "audio", "mix.wav"), "-c:v", "libx264", "-preset", "medium", "-crf", str(crf), "-pix_fmt", "yuv420p",
        "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    base = np.full((H, W, 3), PRETO, np.float32)
    for i in range(int(total * FPS)):
        g = np.random.RandomState(i // 2).randn(H // 2, W // 2, 1).repeat(2, 0).repeat(2, 1) * 2.6  # grão de filme, muda a cada 2 frames
        img = Image.fromarray(np.clip(base + g, 0, 255).astype(np.uint8)).convert("RGBA")
        c = Canvas(img, i / FPS, T, caixas, i); cena(c)
        p.stdin.write(img.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    fora = sorted({(s, tuple(round(v) for v in bb)) for _, s, bb in caixas if bb[0] < 80 or bb[2] > 1000 or bb[1] < 200 or bb[3] > 1620})
    tam = os.path.getsize(out) / 1e6
    print(out, f"{tam:.1f} MB"); print("fora da área segura:", fora if fora else "nenhuma")
    return out
