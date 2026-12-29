"""Pipeline de áudio da equipe de motion da Grillato (skill video-sem-cara-de-ia, etapa voz-som).

Entrada (na pasta do vídeo):
  audio/voz.mp3        narração do ElevenLabs
  audio/palavras.json  [[palavra, inicio_s, fim_s], ...] (campo "words" do ElevenLabs)
Saída:
  audio/mix.wav        voz + música baixa com ducking + efeitos só nas marcas
  tempos.json          cada palavra e cada marca na linha do tempo final

Uso:
  python3 audio_pipeline.py <pasta> --preco <idx> [--virada <idx>] [--cta <idx>] [--velocidade 1.05] [--pausa 0.5] [--cauda 0.8]
  <idx> é o índice (a partir de 0) da palavra em palavras.json. A pausa é inserida antes da palavra --preco e
  ajustada até a pausa MEDIDA (silencedetect, -35 dB) ficar em 0,50 s ± 0,03.
"""
import argparse, json, os, re, subprocess, wave
import numpy as np

SR = 44100
ap = argparse.ArgumentParser()
ap.add_argument("pasta"); ap.add_argument("--preco", type=int, required=True)
ap.add_argument("--virada", type=int); ap.add_argument("--cta", type=int)
ap.add_argument("--velocidade", type=float, default=1.05); ap.add_argument("--pausa", type=float, default=0.5)
ap.add_argument("--cauda", type=float, default=0.8)
a = ap.parse_args()
P = os.path.abspath(a.pasta); A = os.path.join(P, "audio")
pal = json.load(open(os.path.join(A, "palavras.json")))

def run(*c): return subprocess.run(c, check=True, capture_output=True, text=True)
def ler(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def gravar(p, x):
    with wave.open(p, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def acelerar(x):
    x.astype(np.float32).tofile(os.path.join(A, "_tmp.raw"))
    run("ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", os.path.join(A, "_tmp.raw"),
        "-filter:a", f"atempo={a.velocidade}", "-ar", str(SR), "-ac", "1", os.path.join(A, "_tmp.wav"))
    return ler(os.path.join(A, "_tmp.wav"))
def silencios(p):
    out = run("ffmpeg", "-i", p, "-af", "silencedetect=n=-35dB:d=0.15", "-f", "null", "-").stderr
    ini = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", out)]
    fim = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", out)]
    return list(zip(ini, fim))

run("ffmpeg", "-y", "-v", "error", "-i", os.path.join(A, "voz.mp3"), "-ar", str(SR), "-ac", "1", os.path.join(A, "voz.wav"))
v = ler(os.path.join(A, "voz.wav"))
corte = (pal[a.preco - 1][2] + pal[a.preco][1]) / 2
c = int(corte * SR)
p1, p2 = acelerar(v[:c]), acelerar(v[c:])
t_corte = len(p1) / SR
alvo_preco = None
extra = max(0.0, a.pausa - (pal[a.preco][1] - pal[a.preco - 1][2]) / a.velocidade)
for _ in range(8):  # ajusta até a pausa medida bater
    voz = np.concatenate([p1, np.zeros(int(extra * SR), np.float32), p2])
    gravar(os.path.join(A, "_voz_teste.wav"), voz)
    alvo_preco = t_corte + extra + (pal[a.preco][1] - corte) / a.velocidade
    gap = [f - i for i, f in silencios(os.path.join(A, "_voz_teste.wav")) if i < alvo_preco + 0.05 and f > alvo_preco - 0.6]
    medida = max(gap) if gap else 0.0
    if abs(medida - a.pausa) <= 0.03: break
    extra = max(0.0, extra + (a.pausa - medida))
inicio_preco_medido = [f for i, f in silencios(os.path.join(A, "_voz_teste.wav")) if i < alvo_preco + 0.05 and f > alvo_preco - 0.6]
def mapa(t): return t / a.velocidade if t < corte else t_corte + extra + (t - corte) / a.velocidade
fim_voz = mapa(pal[-1][2])
TOTAL = round(fim_voz + a.cauda, 2)
N = int(TOTAL * SR); voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
t = np.arange(N) / SR

# música: acordes suaves gerados em código, ducking sob a voz
def nota(f, ini, dur, amp):
    s, e = int(ini * SR), min(N, int((ini + dur) * SR)); tt = np.arange(e - s) / SR
    o = np.zeros(N, np.float32)
    o[s:e] = amp * np.minimum(1, tt / 0.02) * np.exp(-tt * 2.2) * (np.sin(2*np.pi*f*tt) + .35*np.sin(4*np.pi*f*tt) + .12*np.sin(6*np.pi*f*tt))
    return o
m2f = lambda m: 440 * 2 ** ((m - 69) / 12)
acordes = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]
mus = np.zeros(N, np.float32); bt = 60 / 96; b = 0
while b * bt < TOTAL:
    ac = acordes[(b // 4) % 4]
    for i, m in enumerate(ac): mus += nota(m2f(m), b * bt + .012 * i, 1.6, .05)
    mus += nota(m2f(ac[0] - 12), b * bt, 1.2, .09); b += 1
mus /= np.abs(mus).max()
env = np.convolve(np.abs(voz), np.ones(2205) / 2205, "same")
duck = np.convolve(np.where(env > .01, .07, .12), np.ones(8820) / 8820, "same")
mus *= duck * np.minimum(1, t / .4) * np.minimum(1, (TOTAL - t) / .8)

marcas = {}
for nome, idx in (("preco", a.preco), ("virada", a.virada), ("cta", a.cta)):
    if idx is not None: marcas[nome] = round(mapa(pal[idx][1]), 3)
if inicio_preco_medido: marcas["preco"] = round(max(inicio_preco_medido), 3)
def ding(at, f0):
    L = int(.6 * SR); tt = np.arange(L) / SR
    x = (np.sin(2*np.pi*f0*tt) + .5*np.sin(2*np.pi*f0*2.01*tt) + .25*np.sin(2*np.pi*f0*3.02*tt)) * np.exp(-tt*7)
    x += np.exp(-tt*80) * np.random.RandomState(1).randn(L) * .15
    o = np.zeros(N, np.float32); s = int(at * SR); o[s:s+L] = x[:N-s] * .22; return o
sfx = sum(ding(marcas[k] + .02, f) for k, f in (("preco", 1320), ("virada", 1100), ("cta", 990)) if k in marcas)
mix = voz + mus + sfx
mix /= max(1, np.abs(mix).max() / 0.944)  # pico em -0,5 dBFS
gravar(os.path.join(A, "mix.wav"), mix); gravar(os.path.join(A, "voz_final.wav"), voz)
for f in ("_tmp.raw", "_tmp.wav", "_voz_teste.wav"):
    try: os.remove(os.path.join(A, f))
    except OSError: pass
pausa_medida = [f - i for i, f in silencios(os.path.join(A, "voz_final.wav")) if i < marcas["preco"] + .05 and f > marcas["preco"] - .6]
out = dict(duracao=TOTAL, velocidade=a.velocidade, pausa_antes_preco_medida=round(max(pausa_medida), 3) if pausa_medida else None,
           marcas=marcas, palavras=[dict(i=k, txt=w, ini=round(mapa(s), 3), fim=round(mapa(e), 3)) for k, (w, s, e) in enumerate(pal)])
json.dump(out, open(os.path.join(P, "tempos.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ("duracao", "pausa_antes_preco_medida", "marcas")}, ensure_ascii=False))
