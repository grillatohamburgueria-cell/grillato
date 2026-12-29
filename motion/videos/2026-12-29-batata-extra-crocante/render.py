"""Batata Extra Crocante 400g — R$ 29,90. 1080x1920, texto sincronizado com tempos.json.
Uso: python3 render.py [vN] [fundo.mp4]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(f"{D}/tempos.json"))
TOTAL, MK = T["duracao"], T["marcas"]
w = lambda i: T["palavras"][i]["ini"]          # início da palavra i na linha do tempo final
VER = sys.argv[1] if len(sys.argv) > 1 else "v1"
W, H, FPS = 1080, 1920, 30
BRASA = (255, 106, 26); TXT = (244, 236, 230); SUAVE = (168, 152, 140); FUNDO = (20, 17, 16); CHIP = (37, 31, 28)
def font(p, s): return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{p}.otf", s)
X = 96  # margem lateral (área útil 96–984)

# cenas: trocas sempre depois da palavra anterior e antes da seguinte
S2 = w(8) - 0.05      # "São"
S3 = w(16) - 0.05     # "E pedindo"

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def ap(t, t0, d=0.18): return ease((t - t0) / d)

bg_frames = None
if len(sys.argv) > 2:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[2], "-t", str(TOTAL), "-vf",
        f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True).stdout
    bg_frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
yy, xx = np.mgrid[0:H, 0:W]
glow = np.exp(-(((xx - 840) / 780) ** 2 + ((yy - 270) / 780) ** 2))
base = np.array(FUNDO, np.float32)[None, None] + glow[..., None] * np.array([70, 28, 6], np.float32)[None, None]
def background(i):
    f = bg_frames[min(i, len(bg_frames)-1)].astype(np.float32) * .38 + base * .45 if bg_frames is not None else base.copy()
    f += np.random.RandomState(i).randn(H, W, 1) * 3.2
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))

CAIXAS = []  # (frame, texto, bbox) para a verificação de margem
def put(img, xy, text, fnt, fill, a=1.0, dy=0.0, anchor="la", i=None):
    if a <= 0: return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    pos = (xy[0], xy[1] + (1 - a) * dy)
    d.text(pos, text, font=fnt, fill=fill + (int(255 * a),), anchor=anchor)
    CAIXAS.append((i, text, d.textbbox(pos, text, font=fnt, anchor=anchor)))
    img.alpha_composite(layer)
def put_scaled(img, center, text, fnt, fill, scale, a, i=None):
    if a <= 0: return
    bb = fnt.getbbox(text); tw, th = bb[2] - bb[0] + 20, bb[3] + 20
    t = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); ImageDraw.Draw(t).text((10 - bb[0], 0), text, font=fnt, fill=fill + (int(255 * a),))
    t = t.resize((max(1, int(tw * scale)), max(1, int(th * scale))), Image.LANCZOS)
    x0, y0 = int(center[0] - t.width / 2), int(center[1] - t.height / 2)
    CAIXAS.append((i, text, (x0 + 10 * scale, y0, x0 + t.width - 10 * scale, y0 + t.height)))
    img.alpha_composite(t, (x0, y0))
def pill(img, x, y, text, a, i=None):
    if a <= 0: return 0
    fnt = font("ExtraBold", 64); y = y + (1 - a) * 30
    bb = fnt.getbbox(text); pw, ph = bb[2] - bb[0] + 76, 120
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle((x, y, x + pw, y + ph), radius=ph // 2, fill=CHIP + (int(255 * a),))
    d.text((x + 38, y + ph / 2), text, font=fnt, fill=TXT + (int(255 * a),), anchor="lm")
    CAIXAS.append((i, "[pílula] " + text, (x, y, x + pw, y + ph))); img.alpha_composite(layer)
    return pw

def header(img, a, i):
    put(img, (X, 240), "BATATA EXTRA CROCANTE", font("Black", 60), TXT, a, 24, i=i)
    put(img, (X, 316), "400g  ·  R$ 29,90" if i / FPS >= S3 else "R$ 29,90", font("ExtraBold", 56), TXT, a, 24, i=i)

def frame(i):
    t = i / FPS
    img = background(i).convert("RGBA")
    if t < S2:  # TELA 1 — produto + preço (gancho)
        k = 1 - ap(t, S2 - .12, .12)
        put(img, (X, 470), "BATATA", font("Black", 152), TXT, ap(t, w(0)) * k, 45, i=i)
        put(img, (X, 640), "EXTRA", font("Black", 152), TXT, ap(t, w(1)) * k, 45, i=i)
        put(img, (X, 810), "CROCANTE", font("Black", 152), TXT, ap(t, w(2)) * k, 45, i=i)
        p = (t - MK["preco"]) / .22
        if p >= 0:
            put_scaled(img, (W / 2, 1200), "R$ 29,90", font("Black", 166), BRASA, (1.16 - .16 * ease(p)) if p < 1 else 1, min(1, p * 2) * k, i=i)
    else:
        header(img, ap(t, S2), i)
        if t < S3:  # TELA 2 — quanto vem: 400g, dá pra dividir… ou não (virada)
            put(img, (X, 560), "400g", font("Black", 300), TXT, ap(t, w(9)), 45, i=i)
            put(img, (X, 920), "Dá pra dividir...", font("ExtraBold", 96), TXT, ap(t, w(11)), 30, i=i)
            put(img, (X, 1040), "ou não.", font("Black", 150), BRASA, ap(t, w(14), .2), 40, i=i)
        else:       # TELA 3 — onde pedir + cashback acumulando, CTA no fim
            put(img, (X, 404), "400g · dá pra dividir (ou não)", font("Bold", 40), SUAVE, ap(t, S3), 14, i=i)
            put(img, (X, 540), "pedindo pelo", font("ExtraBold", 76), SUAVE, ap(t, w(17)), 30, i=i)
            pw = pill(img, X, 650, "Anota Aí", ap(t, w(19)), i=i)
            put(img, (X + (pw or 330) + 26, 680), "ou", font("ExtraBold", 64), SUAVE, ap(t, w(21)), 30, i=i)
            pill(img, X, 800, "WhatsApp", ap(t, w(23)), i=i)
            put(img, (X, 990), "ainda volta", font("ExtraBold", 76), TXT, ap(t, w(24)), 30, i=i)
            put(img, (X, 1080), "10%", font("Black", 210), BRASA, ap(t, w(26), .2), 40, i=i)
            put(img, (X + 506, 1150), "de", font("ExtraBold", 76), TXT, ap(t, w(29)), 30, i=i)
            put(img, (X + 506, 1230), "cashback", font("ExtraBold", 76), TXT, ap(t, w(30)), 30, i=i)
            p = (t - MK["cta"]) / .22
            if p >= 0:  # botão branco; palavras do botão entram com a voz
                sc = (1.12 - .12 * ease(p)) if p < 1 else 1.0
                bw, bh = 800, 150; al = int(255 * min(1, p * 2))
                btn = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(btn)
                d.rounded_rectangle((0, 0, bw - 1, bh - 1), radius=75, fill=TXT + (al,))
                f = font("Black", 64); partes = [("PEDE", 31), (" PELO", 32), (" LINK", 33), (" DA", 34), (" BIO", 35)]
                total = d.textlength("".join(s for s, _ in partes), font=f); x0 = (bw - total) / 2; acc = ""
                for s, k in partes:
                    aa = ap(t, w(k), .12)
                    if aa > 0: d.text((x0 + d.textlength(acc, font=f), bh / 2), s, font=f, fill=(26, 13, 5, int(al * aa)), anchor="lm")
                    acc += s
                btn = btn.resize((int(bw * sc), int(bh * sc)), Image.LANCZOS)
                bx, by = int(W / 2 - btn.width / 2), int(1450 - btn.height / 2)
                CAIXAS.append((i, "[botão]", (bx, by, bx + btn.width, by + btn.height))); img.alpha_composite(btn, (bx, by))
    put(img, (W / 2, 1560), "@grillato_ofc  ·  Arapongas-PR", font("Bold", 36), SUAVE, 1, anchor="ma", i=i)
    return img.convert("RGB")

out = f"{D}/grillato_batata_extra_crocante_{VER}.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", f"{D}/audio/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(int(TOTAL * FPS)):
    p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait()
fora = sorted({(txt, tuple(round(v) for v in bb)) for fi, txt, bb in CAIXAS if bb[0] < 80 or bb[2] > 1000 or bb[1] < 200 or bb[3] > 1620})
print(out); print("caixas fora da área segura:", fora if fora else "nenhuma")
