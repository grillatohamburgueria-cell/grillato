# REFERÊNCIA APROVADA (versão B, 720x1280). Para novos vídeos, adapte para 1080x1920 (multiplique posições e tamanhos por 1,5).
import subprocess, numpy as np, wave, os
D = os.path.dirname(os.path.abspath(__file__))
SR = 44100
CUT, SPEED, PAUSE = 12.95, 1.1, 0.14
END = 14.95
TOTAL = 14.6

def run(*a): subprocess.run(a, check=True, capture_output=True)
run("ffmpeg", "-y", "-i", f"{D}/voz2.mp3", "-ar", str(SR), "-ac", "1", f"{D}/voz2.wav")

def readwav(p):
    with wave.open(p) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

def speed(x):
    run("ffmpeg", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "pipe:0" if False else f"{D}/tmp.raw",
        "-filter:a", f"atempo={SPEED}", "-ar", str(SR), "-ac", "1", f"{D}/tmp.wav")
    return readwav(f"{D}/tmp.wav")

v = readwav(f"{D}/voz2.wav")
c = int(CUT * SR)
parts = []
e = int(END * SR); tail = v[c:e].copy(); tail[-int(0.03*SR):] *= np.linspace(1, 0, int(0.03*SR))
for seg in (v[:c], tail):
    seg.astype(np.float32).tofile(f"{D}/tmp.raw")
    parts.append(speed(seg))
voice = np.concatenate([parts[0], np.zeros(int(PAUSE * SR), np.float32), parts[1]])
N = int(TOTAL * SR)
voice = np.pad(voice, (0, max(0, N - len(voice))))[:N]

t = np.arange(N) / SR
# --- music bed: soft warm chords, slow swing, kept very low ---
def note(f, start, dur, amp):
    s, e = int(start * SR), min(N, int((start + dur) * SR))
    tt = np.arange(e - s) / SR
    env = np.minimum(1, tt / 0.02) * np.exp(-tt * 2.2)
    w = np.sin(2*np.pi*f*tt) + 0.35*np.sin(2*np.pi*2*f*tt) + 0.12*np.sin(2*np.pi*3*f*tt)
    out = np.zeros(N, np.float32); out[s:e] = (amp * env * w)
    return out
m2f = lambda m: 440 * 2 ** ((m - 69) / 12)
chords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]]  # Am7 Fmaj7 Cmaj7 G7
music = np.zeros(N, np.float32)
beat = 60 / 96
b = 0; k = 0
while b * beat < TOTAL:
    ch = chords[(b // 4) % 4]
    for i, m in enumerate(ch):
        music += note(m2f(m), b * beat + 0.012 * i, 1.6, 0.05)
    music += note(m2f(ch[0] - 12), b * beat, 1.2, 0.09)  # bass
    if b % 2 == 1:  # off-beat soft tick
        s = int((b * beat + beat / 2) * SR); L = int(0.03 * SR)
        if s + L < N: music[s:s+L] += (np.random.RandomState(b).randn(L) * np.exp(-np.arange(L)/200) * 0.03).astype(np.float32)
    b += 1
music /= np.abs(music).max()
# duck under voice
env = np.convolve(np.abs(voice), np.ones(2205)/2205, mode="same")
duck = np.where(env > 0.01, 0.07, 0.12)
duck = np.convolve(duck, np.ones(8820)/8820, mode="same")
fade = np.minimum(1, t / 0.4) * np.minimum(1, (TOTAL - t) / 0.8)
music = music * duck * fade

# --- SFX: only price and CTA ---
def ding(at, f0):
    L = int(0.6 * SR); tt = np.arange(L) / SR
    x = (np.sin(2*np.pi*f0*tt) + 0.5*np.sin(2*np.pi*f0*2.01*tt) + 0.25*np.sin(2*np.pi*f0*3.02*tt)) * np.exp(-tt*7)
    x += np.exp(-tt*80) * np.random.RandomState(1).randn(L) * 0.15  # soft tap transient
    out = np.zeros(N, np.float32); s = int(at * SR); out[s:s+L] = x[:N-s] * 0.22
    return out
PRICE_T, CTA_T = 12.04, 8.655
sfx = ding(PRICE_T - 0.02, 1320) + ding(CTA_T - 0.02, 990)

mix = voice * 1.0 + music + sfx
mix /= max(1, np.abs(mix).max() / 0.95)
with wave.open(f"{D}/mix2.wav", "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
with wave.open(f"{D}/voz2_final.wav", "w") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((voice * 32767).astype(np.int16).tobytes())
print("ok", len(parts[0]) / SR)
