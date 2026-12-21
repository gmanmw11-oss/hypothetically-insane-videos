"""Wrong Century mixer: narration + synthesized score + SFX -> audio/mix.wav. Run inside an episode folder
after `wc_render.py events`."""
import json, subprocess
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
TL = json.load(open("audio/timeline.json"))
EV = json.load(open("events.json"))
TOTAL = EV["total"]
N = int(TOTAL * SR) + SR // 2
rng = np.random.default_rng(1)


def t_(d): return np.arange(int(d * SR)) / SR
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def noise(d): return rng.standard_normal(int(d * SR))
def hz(m): return 440 * 2 ** ((m - 69) / 12)


def put(buf, sig, at, g=1.0):
    i = int(at * SR)
    if i >= len(buf) or i + len(sig) <= 0:
        return
    if i < 0:
        sig = sig[-i:]; i = 0
    n = min(len(sig), len(buf) - i)
    buf[i:i + n] += sig[:n] * g


def fade(x, a=0.01, r=0.1):
    x = x.copy(); na, nr = int(a * SR), int(r * SR)
    if na: x[:na] *= np.linspace(0, 1, na)
    if nr: x[-nr:] *= np.linspace(1, 0, nr)
    return x


def dec(d, k): return np.exp(-t_(d) * k)


def load(path):
    out = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(out, np.float32).astype(np.float64)


# ------------------------------------------------------------------ voice
voice = np.zeros(N)
for b in TL["beats"]:
    v = load(b["file"])[: int((b["dur"] + 0.05) * SR)]
    put(voice, fade(v, 0.003, 0.04), b["start"])
voice *= 0.5 / (np.sqrt(np.mean(voice[np.abs(voice) > 0.01] ** 2)) + 1e-9) * 0.35

# ------------------------------------------------------------------ music


def saw(f, d, det=0.0):
    t = t_(d)
    ph = (f * (1 + det)) * t
    return 2 * (ph - np.floor(ph + 0.5))


def drone(notes, d, cut=500, det=0.004):
    x = sum(saw(hz(n), d, det) + saw(hz(n), d, -det) for n in notes)
    x = lp(x, cut, 2)
    return x / (np.max(np.abs(x)) + 1e-9)


def pluck(m, d=1.6):
    t = t_(d); f = hz(m)
    x = sum((0.6 ** k) * np.sin(2 * np.pi * f * (k + 1) * t) * np.exp(-t * (3 + 2.5 * k)) for k in range(6))
    return fade(x, 0.002, 0.2)


def tom(d=0.7, f0=95, f1=48):
    t = t_(d)
    f = f1 + (f0 - f1) * np.exp(-t * 18)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)
    x += lp(noise(d), 900) * np.exp(-t * 35) * 0.4
    return x


def section(kind, d):
    t = t_(d)
    sw = np.clip(t / 2.0, 0, 1)
    if kind == "calm":
        x = drone([38, 45, 50], d, 420) * 0.55 * sw * (0.85 + 0.15 * np.sin(2 * np.pi * 0.11 * t))
        scale = [50, 53, 55, 57, 60, 62, 57, 55]
        step = 60 / 72 / 2
        r = np.random.default_rng(7)
        k = 0
        while k * step < d - 0.2:
            if k % 8 in (0, 3, 5, 6) or r.random() < 0.2:
                put(x, pluck(scale[r.integers(len(scale))]) * 0.32, k * step)
            k += 1
        return x
    if kind == "dread":
        x = drone([26, 38, 39], d, 300, 0.006) * 0.7
        x += drone([50, 51], d, 900, 0.01) * 0.18 * np.clip(t / d, 0, 1)
        beat = 60 / 100
        k = 0
        while k * beat < d:
            for off, g in ((0, 1.0), (0.5, 0.45), (0.75, 0.6)):
                put(x, tom() * 0.9 * g, k * beat + off * beat)
            k += 1
        return x * sw
    if kind == "low":
        return (np.sin(2 * np.pi * hz(26) * t) * 0.6 + np.sin(2 * np.pi * hz(38) * t) * 0.3) * np.clip(t / 0.5, 0, 1)
    if kind == "eerie":
        vib = np.sin(2 * np.pi * 5 * t) * 0.003
        x = 0.25 * np.sin(2 * np.pi * hz(69) * t * (1 + vib)) + 0.18 * np.sin(2 * np.pi * hz(74) * t * (1 - vib))
        x += 0.35 * drone([38, 45], d, 300)
        return x * np.clip(t / 0.6, 0, 1)
    return np.zeros(int(d * SR))


music = np.zeros(N)
for m in EV["music"]:
    d = m["t1"] - m["t0"]
    put(music, fade(section(m["kind"], d), 0.02, 0.05), m["t0"])
s0, s1 = EV["silence"]
music[int(s0 * SR):int(s1 * SR)] = 0

# ------------------------------------------------------------------ sfx


def sfx(kind, d):
    t = t_(d)
    if kind == "slosh":
        am = 0.5 + 0.5 * np.sin(2 * np.pi * 0.9 * t) ** 2
        return lp(noise(d), 700) * am * 0.35
    if kind == "whoosh":
        x = bp(noise(d), 300, 3000) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 2
        return x * 0.35
    if kind == "birds":
        x = np.zeros(len(t)); r = np.random.default_rng(3)
        for k in range(6):
            st = r.uniform(0, d - 0.3); dd = 0.12
            tt = t_(dd); f = 3200 + 1600 * np.sin(np.pi * tt / dd)
            put(x, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tt / dd) * 0.06, st)
        return x
    if kind == "clay":
        return (np.sin(2 * np.pi * 420 * t) + 0.5 * np.sin(2 * np.pi * 1130 * t)) * np.exp(-t * 30) * 0.4
    if kind == "street":
        return bp(noise(d), 200, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t)) * 0.08
    if kind == "coins":
        x = np.zeros(len(t)); r = np.random.default_rng(5)
        for k in range(9):
            st = r.uniform(0, d - 0.2); f = r.uniform(2500, 4200)
            tt = t_(0.25)
            put(x, (np.sin(2 * np.pi * f * tt) + 0.6 * np.sin(2 * np.pi * f * 1.48 * tt)) * np.exp(-tt * 22) * 0.18, st)
        return x
    if kind == "thud":
        return tom(d, 120, 45) * 0.9
    if kind == "rumble":
        x = lp(np.cumsum(noise(d)), 120)
        x /= np.max(np.abs(x)) + 1e-9
        return x * np.sin(np.pi * np.clip(t / d, 0, 1)) * 0.5
    if kind == "boom":
        f = 30 + 50 * np.exp(-t * 3)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.5)
        x += lp(noise(d), 400) * np.exp(-t * 4) * 0.6
        return x * 0.9
    if kind == "pebbles":
        x = np.zeros(len(t)); r = np.random.default_rng(9)
        for k in range(int(d * 14)):
            st = r.uniform(0, d - 0.05)
            put(x, bp(noise(0.03), 1500, 5000) * np.exp(-t_(0.03) * 120) * r.uniform(0.05, 0.2), st)
        return x
    if kind == "heartbeat":
        x = np.zeros(len(t))
        for k in range(int(d / 0.8) + 1):
            put(x, tom(0.25, 70, 40) * 0.6, k * 0.8); put(x, tom(0.25, 65, 38) * 0.4, k * 0.8 + 0.22)
        return x
    if kind == "crowd":
        x = sum(bp(noise(d), 250 + 150 * k, 600 + 200 * k) * (0.5 + 0.5 * np.sin(2 * np.pi * (1.3 + k) * t + k)) for k in range(4))
        return x * 0.12 * np.sin(np.pi * np.clip(t / d, 0, 1))
    if kind == "roar":
        x = lp(noise(d), 300) + 0.3 * bp(noise(d), 300, 1200)
        return x * np.clip(t / 1.0, 0, 1) * np.clip((d - t) / 0.6, 0, 1) * 0.35
    if kind == "wind":
        return bp(noise(d), 400, 1400) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.4 * t)) * np.sin(np.pi * t / d) * 0.12
    if kind == "stamp":   # the signature odds hit: low boom + wooden slam + bell ring
        x = np.sin(2 * np.pi * np.cumsum(40 + 60 * np.exp(-t * 9)) / SR) * np.exp(-t * 2.2)
        x += lp(noise(d), 1500) * np.exp(-t * 40) * 0.8
        x += (np.sin(2 * np.pi * 880 * t) + 0.5 * np.sin(2 * np.pi * 1320 * t) + 0.3 * np.sin(2 * np.pi * 2210 * t)) * np.exp(-t * 2.5) * 0.12
        return x
    if kind == "crackle":
        x = np.zeros(len(t)); r = np.random.default_rng(11)
        for k in range(int(d * 18)):
            put(x, hp(noise(0.01), 2000) * r.uniform(0.02, 0.12), r.uniform(0, d - 0.02))
        return x + lp(noise(d), 300) * 0.03
    return np.zeros(len(t))


fx = np.zeros(N)
for e in EV["events"]:
    put(fx, fade(sfx(e["kind"], e["dur"]), 0.005, 0.08), e["t"])
fx[int(s0 * SR):int(s1 * SR)] = 0

# ------------------------------------------------------------------ duck + sum
env = np.convolve(np.abs(voice), np.ones(SR // 20) / (SR // 20), mode="same")
duck = 1 - 0.55 * np.clip(env / (np.percentile(env[env > 1e-4], 50) + 1e-9), 0, 1)
duck = np.convolve(duck, np.ones(SR // 10) / (SR // 10), mode="same")
mix = voice + music * 0.10 * duck + fx * 0.55 * (0.6 + 0.4 * duck)
mix /= max(1.0, np.max(np.abs(mix)) / 0.95)
wavfile.write("audio/mix.wav", SR, (mix * 32767).astype(np.int16))
print("mix ok", round(len(mix) / SR, 2), "s")
