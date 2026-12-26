# REFERÊNCIA APROVADA (versão B, 720x1280). Para novos vídeos, adapte para 1080x1920 (multiplique posições e tamanhos por 1,5).
"""Grillato — aviso de fim de ano no modelo 2 (Supremo Duplo). 720x1280, texto sincronizado com a voz.
Uso: python3 render2.py [fundo.mp4]  (fundo opcional: vídeo real do Supremo, escurecido atrás do texto)"""
import subprocess, sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFont

D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, TOTAL = 720, 1280, 30, 14.6
BRASA = (255, 106, 26); TXT = (244, 236, 230); SUAVE = (168, 152, 140); FUNDO = (20, 17, 16); CHIP = (37, 31, 28)
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
def font(w, s): return ImageFont.truetype(F.format(w), s)

T = dict(supremo=0.19, duplo=0.771, vai=1.097, folga=1.667,
         d23=2.523, d24=3.473, d25=4.391, d30=5.435, d31=6.058, d1=6.734,
         gente=7.367, nao=7.832, atende=7.979,
         garante=8.655, outros=9.373, grillato=10.301, supremo2=10.839, duplo2=11.23, preco=12.04, fim=13.65)
S2, S3 = 2.45, 8.60

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def ap(t, t0, d=0.18): return ease((t - t0) / d)

bg_frames = None
if len(sys.argv) > 1:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-t", str(TOTAL), "-vf",
        f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    bg_frames = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)

yy, xx = np.mgrid[0:H, 0:W]
glow = np.exp(-(((xx - 560) / 520) ** 2 + ((yy - 180) / 520) ** 2))
base = np.array(FUNDO, np.float32)[None, None] + glow[..., None] * np.array([70, 28, 6], np.float32)[None, None]

def background(i):
    f = bg_frames[min(i, len(bg_frames) - 1)].astype(np.float32) * 0.38 + base * 0.45 if bg_frames is not None and len(bg_frames) else base.copy()
    f += np.random.RandomState(i).randn(H, W, 1) * 3.2
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))

def put(img, xy, text, fnt, fill, a=1.0, dy=0.0, anchor="la"):
    if a <= 0: return
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((xy[0], xy[1] + (1 - a) * dy), text, font=fnt, fill=fill + (int(255 * a),), anchor=anchor)
    img.alpha_composite(layer)

def put_scaled(img, center, text, fnt, fill, scale, a):
    if a <= 0: return
    bb = fnt.getbbox(text); w, h = bb[2] - bb[0] + 20, bb[3] + 20
    t = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(t).text((10 - bb[0], 0), text, font=fnt, fill=fill + (int(255 * a),))
    t = t.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
    img.alpha_composite(t, (int(center[0] - t.width / 2), int(center[1] - t.height / 2)))

def chip(img, x, y, text, a, closed):
    if a <= 0: return
    y = y + (1 - a) * 24; w, h = 132, 120
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle((x, y, x + w, y + h), radius=22, fill=CHIP + (int(255 * a),))
    d.text((x + w / 2, y + h / 2), text, font=font("Black", 58), fill=(SUAVE if closed else TXT) + (int(255 * a),), anchor="mm")
    if closed:  # risco: dia fechado
        d.line((x + 22, y + h - 30, x + w - 22, y + 30), fill=TXT + (int(200 * closed),), width=6)
    img.alpha_composite(layer)

X = 64
f_tag = font("Bold", 26)

def header(img, a, folga=True):
    put(img, (X, 150), "GRILLATO SUPREMO DUPLO", font("Black", 40), TXT, a, 20)
    if folga: put(img, (X, 200), "de folga", font("ExtraBold", 40), TXT, a, 20)

def pill(img, xy, text, a):
    if a <= 0: return
    fnt = font("ExtraBold", 50); x, y = xy[0], xy[1] + (1 - a) * 24
    bb = fnt.getbbox(text); w = bb[2] - bb[0] + 56; h = 84
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=CHIP + (int(255 * a),))
    d.text((x + 28, y + h / 2), text, font=fnt, fill=TXT + (int(255 * a),), anchor="lm")
    img.alpha_composite(layer)

def frame(i):
    t = i / FPS
    img = background(i).convert("RGBA")
    put(img, (X, 82), "GRILLATO ●", f_tag, SUAVE, 1)
    if t < S2:  # TELA 1 — produto e a notícia
        k = 1 - ap(t, S2 - 0.12, 0.12)
        put(img, (X, 300), "O SUPREMO", font("Black", 96), TXT, ap(t, T["supremo"]) * k, 30)
        put(img, (X, 404), "DUPLO", font("Black", 96), TXT, ap(t, T["duplo"]) * k, 30)
        put(img, (X, 540), "vai tirar", font("ExtraBold", 58), SUAVE, ap(t, T["vai"]) * k, 20)
        put(img, (X, 606), "FOLGA", font("Black", 168), BRASA, ap(t, T["folga"], 0.2) * k, 40)
    elif t < S3:  # TELA 2 — os dias fechados acumulam
        header(img, ap(t, S2))
        closed = ease((t - T["nao"]) / 0.3) if t >= T["nao"] else 0
        put(img, (X, 300), "DEZEMBRO", font("Bold", 28), SUAVE, ap(t, T["d23"]), 10)
        for n, (d, key) in enumerate([("23", "d23"), ("24", "d24"), ("25", "d25"), ("30", "d30"), ("31", "d31")]):
            chip(img, X + (n % 3) * 152, 348 + (n // 3) * 140, d, ap(t, T[key]), closed)
        put(img, (X, 646), "JANEIRO", font("Bold", 28), SUAVE, ap(t, T["d1"]), 10)
        chip(img, X, 694, "1º", ap(t, T["d1"]), closed)
        put(img, (X, 890), "a gente", font("ExtraBold", 58), TXT, ap(t, T["gente"]), 20)
        put(img, (X + 222, 890), "não", font("Black", 58), BRASA, ap(t, T["nao"]), 20)
        put(img, (X + 352, 890), "atende", font("ExtraBold", 58), TXT, ap(t, T["atende"]), 20)
    else:  # TELA 3 — garante o seu: produto, preço e onde pedir
        a = ap(t, S3)
        put(img, (X, 150), "Fechado: 23, 24, 25, 30 e 31/12 e 1º/1", font("Bold", 26), SUAVE, a, 10)
        put(img, (X, 250), "Garante o seu", font("ExtraBold", 58), TXT, ap(t, T["garante"]), 20)
        put(img, (X, 322), "nos outros dias", font("ExtraBold", 58), TXT, ap(t, T["outros"]), 20)
        put(img, (X, 470), "GRILLATO", font("Black", 92), TXT, ap(t, T["grillato"]), 30)
        put(img, (X, 570), "SUPREMO", font("Black", 92), TXT, ap(t, T["supremo2"]), 30)
        put(img, (X, 670), "DUPLO", font("Black", 92), TXT, ap(t, T["duplo2"]), 30)
        p = (t - T["preco"]) / 0.22
        if p >= 0:
            sc = 1.16 - 0.16 * ease(p) if p < 1 else 1.0
            put_scaled(img, (W / 2 - 4, 880), "R$ 42,90", font("Black", 116), BRASA, sc, min(1, p * 2))
        af = ap(t, T["fim"], 0.25)
        put(img, (X, 990), "pede no", font("Bold", 30), SUAVE, af, 12)
        xx = X
        for n, ch in enumerate(["WhatsApp", "iFood", "Keeta"]):
            fnt = font("ExtraBold", 34); bb = fnt.getbbox(ch); w = bb[2] - bb[0] + 40
            aa = ap(t, T["fim"] + 0.12 * n, 0.25)
            if aa > 0:
                layer = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
                y = 1034 + (1 - aa) * 14
                d.rounded_rectangle((xx, y, xx + w, y + 60), radius=30, fill=CHIP + (int(255 * aa),))
                d.text((xx + 20, y + 30), ch, font=fnt, fill=TXT + (int(255 * aa),), anchor="lm")
                img.alpha_composite(layer)
            xx += w + 14
    put(img, (X, 1160), "@grillato_ofc  ·  Arapongas-PR", f_tag, SUAVE, 1)
    return img.convert("RGB")

out = f"{D}/grillato_aviso_fim_de_ano_v3.mp4"
p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", f"{D}/mix2.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(int(TOTAL * FPS)):
    p.stdin.write(frame(i).tobytes())
p.stdin.close(); p.wait()
print(out)
