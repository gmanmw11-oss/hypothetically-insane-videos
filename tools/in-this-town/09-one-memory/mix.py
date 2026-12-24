#!/usr/bin/env python3
"""Cinematic score + ~25 kinds of SFX + processed dramatic narration -> audio/mix.wav (stereo)."""
import json, subprocess, wave, math
import numpy as np
from scipy.signal import butter, lfilter, sosfilt

SR = 48000
LINES = json.load(open("audio/lines.json"))
EVENTS = json.load(open("events.json"))
META = json.load(open("meta.json"))
R0 = META.get("root", 33)
t = 0.05
for sc in LINES:
    for l in sc: l["start"] = t; t += l["dur"] + l["pause"]
TOTAL = t + 0.3
N = int(TOTAL * SR) + SR
rng = np.random.default_rng(5)
starts = [sc[0]["start"] for sc in LINES]
def lt(i, j): return LINES[i][j]["start"]

def tt(d): return np.arange(int(d * SR)) / SR
def put(buf, sig, at):
    j = int(at * SR)
    if j < 0: sig = sig[-j:]; j = 0
    if j >= len(buf): return
    buf[j:j + len(sig)] += sig[: len(buf) - j]
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, f1, f2, o=2): return sosfilt(butter(o, [f1, f2], "band", fs=SR, output="sos"), x)
def env_ad(n, a=0.01, r=None):
    x = np.arange(n) / SR; e = np.minimum(1, x / max(a, 1e-4))
    if r: e *= np.exp(-x / r)
    return e
def fade(x, fi=0.05, fo=0.2):
    n = len(x); a = min(n, int(fi * SR)); b = min(n, int(fo * SR))
    x[:a] *= np.linspace(0, 1, a); x[n - b:] *= np.linspace(1, 0, b); return x
def noise(d): return rng.standard_normal(int(d * SR))
def load(p):
    raw = subprocess.check_output(["ffmpeg", "-loglevel", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype=np.float32).copy()

# ---------- narration: warm low end + short cinematic reverb ----------
voice = np.zeros(N)
for sc in LINES:
    for l in sc:
        a = load(l["file"])[: int((l["dur"] + 0.25) * SR)]
        a = a * float(np.clip(0.13 / (np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)) + 1e-6), .8, 2.2)) * 10 ** (l.get('gain', 0) / 20)   # level-match speakers (gain only)
        put(voice, fade(a, 0.005, 0.08), l["start"])
voice_proc = voice  # untouched narration: no EQ, no reverb, no pitch

# ---------- score ----------
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def saw(f, d):
    x = tt(d); return 2 * ((x * f) % 1) - 1
music = np.zeros(N)
# drone: detuned low saws, lowpassed, slowly swelling
for f in (hz(R0), hz(R0) * 1.004, hz(R0 + 7), hz(R0 + 12) * 0.997):
    music += lp(saw(f, TOTAL + 1)[:N], 380) * 0.07
lfo = 0.75 + 0.25 * np.sin(2 * np.pi * 0.07 * np.arange(N) / SR)
music *= lfo
# pulsing bass on 8ths (tension engine), intensity rises scene by scene
bpm = META.get('bpm', 100); e8 = 60 / bpm / 2
intens = [0.5, 0.6, 0.7, 0.8, 0.6, 0.95, 1.0, 1.0, 0.6]
k = 0; tb = 0.0
while tb < TOTAL:
    sc_i = max(i for i, s in enumerate(starts) if s <= tb + 0.01) if tb >= starts[0] else 0
    if k % 2 == 0 or intens[min(sc_i, len(intens)-1)] > 0.75:
        x = tt(0.22); note = hz(R0 if (k // 16) % 2 == 0 else R0 - 2) * 2
        put(music, np.sin(2 * np.pi * note * x) * np.exp(-x * 12) * 0.22 * intens[min(sc_i, len(intens)-1)], tb)
    k += 1; tb += e8
# string-like tension pad (minor 2nd cluster) in the danger scenes
pad = np.zeros(N)
for f in (hz(R0 + 24), hz(R0 + 25), hz(R0 + 31)):
    pad += lp(saw(f, TOTAL + 1)[:N] + saw(f * 1.003, TOTAL + 1)[:N], 1400) * 0.018
padenv = np.zeros(N)
SS = lambda k: starts[k] if k < len(starts) else TOTAL
for a, b, lvl in ((SS(3), SS(4), 0.6), (SS(5), SS(8), 1.0)):
    i0, i1 = int(a * SR), int(b * SR); padenv[i0:i1] = lvl
def _ma(a, n):
    c = np.cumsum(np.concatenate([np.zeros(1), a])); h = n // 2
    i0 = np.clip(np.arange(len(a)) - h, 0, len(a)); i1 = np.clip(np.arange(len(a)) - h + n, 0, len(a))
    return (c[i1] - c[i0]) / n
padenv = _ma(padenv, int(0.8 * SR))
music += pad * padenv
gate = np.ones(N); g0, g1 = int((META['twist'] - 0.2) * SR), int((META['twist'] + 0.9) * SR)
gate[g0:g1] = 0.15; gate = _ma(gate, 2400)
music *= gate
# ending: lift
fo = int((TOTAL - 2.0) * SR); music[fo:] *= np.linspace(1, 0, N - fo)

if META.get("mood") == "happy":
    def pluck(f, d, bright=3000, dec=9.0, shape="sq"):
        x = tt(d)
        w = np.sign(np.sin(2*np.pi*f*x))*0.5 + 0.5*np.sin(2*np.pi*f*x) if shape == "sq" else np.sin(2*np.pi*f*x)
        return lp(w * np.exp(-x*dec), bright)
    beat = 60 / META.get("bpm", 120); bar = beat * 4
    RT = META.get("root", 60)
    prog = [(0, (0, 4, 7)), (7, (7, 11, 14)), (9, (9, 12, 16)), (5, (5, 9, 12))]
    music = np.zeros(N)
    nb = int(TOTAL / bar) + 2
    # per-scene energy: hook full, twist break, ending full
    def energy(t0):
        si = max([i for i, s in enumerate(starts) if s <= t0 + 0.01] or [0])
        return [1.0, 0.8, 0.85, 0.9, 0.9, 0.95, 1.0, 0.7, 1.0][si] if si < 9 else 1.0
    for b in range(nb):
        t0 = b * bar
        if t0 > TOTAL: break
        root, ch = prog[b % 4]; e = energy(t0)
        # pad chord
        x = tt(bar)
        pad = sum(np.sin(2*np.pi*hz(RT + n)*x) + 0.3*np.sin(2*np.pi*hz(RT + n)*2.003*x) for n in ch)
        put(music, pad * 0.012 * e * np.minimum(1, x / 0.08) * np.minimum(1, (bar - x) / 0.1), t0)
        for k in range(16):
            ts = t0 + k * beat / 4
            # arp 16ths
            n = ch[[0, 1, 2, 1][k % 4]] + 12 + (12 if k % 8 >= 4 else 0)
            put(music, pluck(hz(RT + n), 0.18, 3500, 16) * 0.035 * e, ts)
            if k % 2 == 0:   # bass 8ths
                bn = RT - 24 + root + (12 if k % 4 == 2 else 0)
                put(music, pluck(hz(bn), 0.2, 900, 10, "sine") * 0.16 * e, ts)
            if k % 4 == 0:   # kick
                xk = tt(0.25); put(music, np.sin(2*np.pi*(45 + 90*np.exp(-xk*30))*xk) * np.exp(-xk*12) * 0.35 * e, ts)
            if k % 8 == 4:   # clap
                put(music, bp(noise(0.15), 900, 3000) * np.exp(-tt(0.15)*25) * 0.18 * e, ts)
            if k % 2 == 1:   # hat
                put(music, hp(noise(0.05), 7000) * np.exp(-tt(0.05)*80) * 0.06 * e, ts)
    gate = np.ones(N); g0, g1 = int((META['twist'] - 0.2) * SR), int((META['twist'] + 1.0) * SR)
    gate[g0:g1] = 0.12; gate = _ma(gate, 2400)
    music *= gate
    music = music[:N]
    music *= 0.063 / (np.sqrt(np.mean(music ** 2)) + 1e-9)    # level-match the old score
    fo = int((TOTAL - 1.5) * SR); music[fo:] *= np.linspace(1, 0, N - fo)
if META.get("mood") == "horror":
    RT = META.get("root", 38); music = np.zeros(N)
    def sc_at(t0): return max([i for i, s in enumerate(starts) if s <= t0 + 0.01] or [0])
    tw = META["twist"]
    # 1) sub drone: detuned low saws, very dark, slow breathing swell
    for f, a_ in ((hz(RT), .09), (hz(RT) * 1.006, .07), (hz(RT + 6), .045), (hz(RT - 12), .08)):
        music += lp(saw(f, TOTAL + 1)[:N], 160) * a_
    music *= 0.7 + 0.3 * np.sin(2 * np.pi * 0.11 * np.arange(N) / SR)
    # 2) dissonant high string cluster (minor 2nd + tritone) with tremolo, grows over the story
    x = np.arange(N) / SR; cl = np.zeros(N)
    for f in (hz(RT + 36), hz(RT + 37), hz(RT + 42)):
        cl += lp(saw(f, TOTAL + 1)[:N] + saw(f * 1.004, TOTAL + 1)[:N], 2200)
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 6.5 * x)
    grow = np.clip(x / max(1, tw), 0, 1) ** 1.5
    music += cl * trem * (0.004 + 0.014 * grow)
    # 3) broken music box: sparse detuned bells in a minor key, until the knock
    beat = 60 / META.get("bpm", 70); mel = [0, 3, 7, 6, 3, 0, -1, 0, 3, 8, 7, 3]
    k = 0; t0 = 0.6
    while t0 < tw - 0.5:
        n = RT + 48 + mel[k % len(mel)]; d = 1.6; xb = tt(d)
        b_ = (np.sin(2 * np.pi * hz(n) * xb) + 0.4 * np.sin(2 * np.pi * hz(n) * 2.76 * xb) * np.exp(-xb * 6)) * np.exp(-xb * 3.2)
        b_ *= 1 + 0.004 * np.sin(2 * np.pi * 5 * xb)
        put(music, b_ * 0.05, t0 + 0.03 * rng.standard_normal())
        k += 1; t0 += beat * (2 if k % 4 else 3)
    # 4) metallic scrapes every few seconds
    t0 = 2.5
    while t0 < TOTAL - 2:
        d = 1.4; xs = tt(d); fc = 900 + 1400 * rng.random()
        sc_ = bp(noise(d), fc, fc * 1.25, 4) * np.sin(np.pi * xs / d) ** 2
        put(music, sc_ * 0.06, t0); t0 += 4 + 3 * rng.random()
    # 5) slow heartbeat thumps after the twist
    t0 = tw; bt = 0.95
    while t0 < TOTAL - 1:
        for off, a_ in ((0, 0.26), (0.22, 0.17)):
            xk = tt(0.3); put(music, np.sin(2 * np.pi * (42 + 30 * np.exp(-xk * 25)) * xk) * np.exp(-xk * 14) * a_, t0 + off)
        t0 += bt; bt = max(0.62, bt - 0.02)
    # 6) reverse swells into each late scene, then a drop to silence on the cut
    for si in range(3, len(starts)):
        d = 1.8; xr = tt(d); sw = lp(noise(d), 1800) * (xr / d) ** 3 * 0.12
        sw += np.sin(2 * np.pi * hz(RT + 24) * xr) * (xr / d) ** 3 * 0.05
        put(music, sw, starts[si] - d)
    gate = np.ones(N); g0, g1 = int((tw - 0.05) * SR), int((tw + 1.1) * SR)
    gate[g0:g1] = 0.1; gate = _ma(gate, 2400); music *= gate
    music = music[:N]
    music *= 0.07 / (np.sqrt(np.mean(music ** 2)) + 1e-9)
    fo = int((TOTAL - 1.5) * SR); music[fo:] *= np.linspace(1, 0, N - fo)

# ---------- original dreamy bedroom-synth loop (own chords + melody) ----------
def synthbed():
    B = 60 / 96; bar = 4 * B; out = np.zeros(N); drums = np.zeros(N)
    chords = [(53, (57, 60, 64, 67)), (52, (55, 59, 62, 66)), (50, (53, 57, 60, 64)), (55, (53, 59, 62, 69))]
    tune = [(0, 76), (1.5, 74), (2.5, 72), (4, 71), (6.5, 74), (8, 72), (9.5, 69), (10.5, 72), (12, 74), (14, 71), (15, 67)]
    tri = lambda ph: 2 / np.pi * np.arcsin(np.sin(2 * np.pi * ph))
    def note(f, d, wob=.0025, h=.35):
        x = tt(d); ph = np.cumsum(f * (1 + wob * np.sin(2 * np.pi * 1.1 * x + f))) / SR
        return tri(ph) + h * tri(ph * 1.006) + h * .4 * np.sign(np.sin(2 * np.pi * ph * .998)) * .5
    tw = META["twist"]; last = LINES[-3][0]["start"]
    for b in range(int(TOTAL / bar) + 1):
        t0 = b * bar; bass, ch = chords[b % 4]; x = tt(bar + .3)
        pad = sum(note(hz(n), bar + .3) for n in ch); put(out, lp(pad, 1300) * np.minimum(1, x / .12) * np.minimum(1, (bar + .3 - x) / .3) * .05, t0)
        for k in range(8):
            put(out, lp(note(hz(bass - 12), B * .5, 0, .2) * env_ad(int(B * .5 * SR), .006, .2), 700) * (.26 if k % 2 == 0 else .16), t0 + k * B / 2)
            n = ch[(0, 2, 1, 3, 2, 1, 3, 2)[k]] + 12; d = .5; put(out, lp(note(hz(n), d) * env_ad(int(d * SR), .004, .13), 2600) * .055, t0 + k * B / 2)
        for k in range(4):
            xk = tt(.22)
            if k in (0, 2): put(drums, np.sin(2 * np.pi * (48 + 80 * np.exp(-xk * 32)) * xk) * np.exp(-xk * 15) * .34, t0 + k * B)
            if k in (1, 3): put(drums, bp(noise(.18), 700, 4200) * np.exp(-tt(.18) * 26) * .15, t0 + k * B)
            for h_ in (0, .5): put(drums, hp(noise(.04), 6500) * np.exp(-tt(.04) * 90) * .035, t0 + (k + h_) * B)
        if b % 4 == 0 and b >= 4:
            for at, n in tune:
                d = .9; put(out, lp(note(hz(n), d, .004) * env_ad(int(d * SR), .02, .35), 2400) * .075, t0 + at * B)
    wet = out.copy()
    for dl, g in ((.19, .3), (.31, .22), (.47, .14)): j = int(dl * SR); wet[j:] += out[:-j] * g
    g = np.ones(N)                                   # drums drop out for the reveal and for Mom's goodbye
    for a, z in ((tw - 1.2, tw + .1), (LINES[-2][0]["start"], LINES[-1][0]["start"])): g[int(a * SR):int(z * SR)] = 0
    y = wet * (.45 + .55 * _ma(g, 4800)) + drums * _ma(g, 2400)
    y *= .07 / np.sqrt(np.mean(y ** 2)); f = int((TOTAL - 1.2) * SR); y[f:] *= np.linspace(1, 0, N - f); return y
music = synthbed()
# duck under narration
env = _ma(np.abs(voice), int(0.15 * SR)); env /= env.max() + 1e-9
music *= 1 - 0.45 * np.clip(env * 5, 0, 1)

# ---------- SFX ----------
def boom(d=2.2):
    x = tt(d); s = np.sin(2 * np.pi * (38 + 70 * np.exp(-x * 7)) * x) * np.exp(-x * 1.6)
    s += lp(noise(d), 300) * np.exp(-x * 3) * 0.8
    s += bp(noise(d), 400, 2500) * np.exp(-x * 12) * 0.4   # braam bite
    return s * 0.9
def hit():
    x = tt(1.0); return (np.sin(2 * np.pi * (55 + 60 * np.exp(-x * 10)) * x) * np.exp(-x * 4) + hp(noise(1.0), 3000) * np.exp(-x * 25) * 0.5) * 0.8
def stamp():
    x = tt(0.4); return (np.sin(2 * np.pi * (80 + 140 * np.exp(-x * 35)) * x) * np.exp(-x * 10) + lp(noise(0.4), 2500) * np.exp(-x * 30) * 0.6) * 0.9
def whoosh(d=0.6):
    x = tt(d); s = bp(noise(d), 300, 3000) * np.sin(np.pi * x / d) ** 2; return s * 0.5
def riser(d=2.0):
    x = tt(d); f = 200 + 1800 * (x / d) ** 2
    s = bp(noise(d), 500, 6000) * (x / d) ** 2 * 0.4 + np.sin(2 * np.pi * np.cumsum(f) / SR) * (x / d) ** 3 * 0.12
    return s
def wind(d=4.0):
    n = noise(d); mod = 0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * tt(d) + rng.uniform(0, 6))
    s = (lp(n, 500) * 1.4 + bp(n, 700, 1600) * 0.5 * mod) * mod
    return fade(s * 0.55, 0.6, 1.0)
def thunder():
    d = 3.0; x = tt(d); s = lp(noise(d), 180) * np.exp(-x * 1.2) * 2.2 + hp(noise(d), 1500) * np.exp(-x * 18) * 0.6
    return s * 0.7
def alarm(d=2.0):
    x = tt(d); sq = np.sign(np.sin(2 * np.pi * 880 * x)) * (np.sin(2 * np.pi * 2.5 * x) > 0)
    return lp(sq, 3000) * 0.07
def heartbeat(d=3.0):
    out = np.zeros(int(d * SR)); beat = 60 / 92
    for k in range(int(d / beat) + 1):
        for off, a in ((0, 1.0), (0.18, 0.7)):
            x = tt(0.25); s = np.sin(2 * np.pi * 52 * x) * np.exp(-x * 18) * a
            j = int((k * beat + off) * SR); out[j:j + len(s)] += s[: max(0, len(out) - j)]
    return out * 0.8
def count(d=2.0):
    out = np.zeros(int(d * SR))
    for k in range(26):
        x = tt(0.03); s = np.sin(2 * np.pi * 2400 * x) * np.exp(-x * 150) * 0.18
        j = int(d * SR * (k / 26) ** 0.8); out[j:j + len(s)] += s[: max(0, len(out) - j)]
    return out
def thud():
    x = tt(0.8); return np.sin(2 * np.pi * (45 + 50 * np.exp(-x * 14)) * x) * np.exp(-x * 5) * 1.0
def crack():
    out = np.zeros(int(0.6 * SR))
    for k in range(9):
        s = hp(noise(0.03), 2000) * np.exp(-tt(0.03) * 120) * rng.uniform(0.3, 0.8)
        j = int(rng.uniform(0, 0.45) * SR); out[j:j + len(s)] += s
    return out
def glass():
    x = tt(1.2); s = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * r) for f, r in ((2637, 6), (3520, 8), (4186, 10))) * 0.08
    c = crack(); s[: len(c)] += c * 1.2
    return s
def freeze(d=1.6):
    x = tt(d); s = hp(noise(d), 5000) * (0.3 + 0.7 * x / d) * 0.25
    s += sum(np.sin(2 * np.pi * f * x) for f in (3136, 3951)) * 0.02 * np.exp(-x * 1.5)
    return fade(s, 0.1, 0.4)
def radio(d=5.0):
    x = tt(d); out = np.zeros(len(x))
    for k in range(int(d / 0.9)):
        s = np.sin(2 * np.pi * 1200 * tt(0.08)) * np.exp(-tt(0.08) * 30) * 0.12
        j = int(k * 0.9 * SR); out[j:j + len(s)] += s[: max(0, len(out) - j)]
    out += bp(noise(d), 1500, 4000) * 0.025
    return out
def static(d=1.0):
    return bp(noise(d), 800, 7000) * 0.35 * (0.6 + 0.4 * (rng.random(int(d * SR)) > 0.4))
def cut():
    return -hit() * 0.0 + hit()
def flatline(d=1.4):
    x = tt(d); return fade(np.sin(2 * np.pi * 1000 * x) * 0.08, 0.01, 0.4)
def creak(d=3.0):
    x = tt(d); f = 70 + 30 * np.sin(2 * np.pi * 0.4 * x)
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 7 * x)) ** 4
    return fade(lp(s, 1200) * 0.18, 0.3, 0.6)
def zap():
    x = tt(0.5); s = hp(noise(0.5), 1500) * np.exp(-x * 9) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 60 * x)))
    return s * 0.45
def splash():
    x = tt(1.4); return lp(noise(1.4), 1800) * np.exp(-x * 3) * 0.5 + np.sin(2 * np.pi * (300 - 150 * x) * x) * np.exp(-x * 6) * 0.2
def drone(d=8.0):
    x = tt(d); s = sum(np.sin(2 * np.pi * f * x + 2 * np.sin(2 * np.pi * 0.3 * x)) for f in (110, 110.7, 165.3)) * 0.03
    s += bp(noise(d), 2000, 6000) * 0.01 * (np.sin(2 * np.pi * 13 * x) > 0.6)
    return fade(s, 0.8, 1.0)
def sizzle(d=8.0):
    s = lp(noise(d), 900) * 0.25 + hp(noise(d), 4000) * 0.06
    return fade(s * (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * tt(d))), 0.5, 1.0)
def gulp():
    x = tt(1.2); f = 220 - 160 * (x / 1.2)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 1.5) * 0.4 + lp(noise(1.2), 300) * np.exp(-x * 2) * 0.6
def pop():
    x = tt(0.12); return np.sin(2 * np.pi * (600 + 700 * np.exp(-x * 40)) * x) * np.exp(-x * 35) * 0.5
def ding():
    x = tt(1.0); return sum(np.sin(2 * np.pi * f * x) * np.exp(-x * 4) for f in (1318, 1976, 2637)) * 0.1


def ticking(d=4.0):
    out = np.zeros(int(d * SR))
    for k in range(int(d / 0.5)):
        x = tt(0.05); s_ = hp(noise(0.05), 2500) * np.exp(-x * 140) * (0.35 if k % 2 == 0 else 0.25)
        j = int(k * 0.5 * SR); out[j:j + len(s_)] += s_[: max(0, len(out) - j)]
    return out
def warp(d=2.0):
    x = tt(d); f = 120 + 500 * (x / d) ** 1.5
    s_ = np.sin(2 * np.pi * np.cumsum(f) / SR + 4 * np.sin(2 * np.pi * 3 * x)) * 0.18
    return fade(s_ + bp(noise(d), 400, 2000) * 0.15 * (x / d), 0.2, 0.4)
def stretch(d=6.0):
    x = tt(d); f = 90 - 40 * (x / d)
    s_ = lp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 600) * 0.12 * (x / d)
    return fade(s_ + creak(d) * 0.8, 0.5, 0.6)
def boing():
    x = tt(0.7); return np.sin(2 * np.pi * (200 + 120 * np.sin(2 * np.pi * 9 * x) * np.exp(-x * 4)) * x) * np.exp(-x * 4) * 0.35
def relief():
    x = tt(1.4); return sum(np.sin(2 * np.pi * f * x) for f in (523, 659, 784)) * np.exp(-x * 2.5) * 0.08 * np.minimum(1, x * 20)
def slowdown(d=6.0):
    out = np.zeros(int(d * SR)); tpos = 0.0; gap = 0.25
    while tpos < d - 0.1:
        x = tt(0.06); s_ = hp(noise(0.06), 2000) * np.exp(-x * 120) * 0.35
        j = int(tpos * SR); out[j:j + len(s_)] += s_[: max(0, len(out) - j)]
        tpos += gap; gap *= 1.35
    x = tt(d); out += np.sin(2 * np.pi * (300 * (1 - 0.8 * x / d)) * x) * 0.05 * (x / d)
    return out

def rumble(d=5.0):
    x = tt(d); s_ = lp(noise(d), 90, 4) * 3.0 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.5 * x))
    return fade(s_ * 0.6, 0.6, 0.8)
def lava(d=5.0):
    out = lp(noise(d), 250) * 0.4
    for k in range(int(d * 5)):
        x = tt(0.12); f = rng.uniform(80, 220)
        b = np.sin(2 * np.pi * (f + 300 * x) * x) * np.exp(-x * 30) * rng.uniform(0.1, 0.3)
        j = int(rng.uniform(0, d - 0.15) * SR); out[j:j + len(b)] += b
    return fade(out * 0.6, 0.4, 0.6)
def clap():
    x = tt(0.25); return (hp(noise(0.25), 1200) * np.exp(-x * 40) + np.sin(2 * np.pi * 180 * x) * np.exp(-x * 30) * 0.5) * 0.6
def fire(d=4.0):
    out = lp(noise(d), 600) * 0.25
    for k in range(int(d * 18)):
        c = hp(noise(0.02), 1500) * np.exp(-tt(0.02) * 200) * rng.uniform(0.2, 0.7)
        j = int(rng.uniform(0, d - 0.03) * SR); out[j:j + len(c)] += c
    return fade(out * 0.6, 0.3, 0.5)
def hiss(d=4.0):
    x = tt(d); return fade(hp(noise(d), 3500) * 0.12 * (0.4 + 0.6 * x / d), 0.4, 0.6)
def projector(d=2.0):
    out = np.zeros(int(d * SR))
    for k in range(int(d * 24)):
        c = hp(noise(0.01), 2000) * np.exp(-tt(0.01) * 400) * 0.25
        j = int(k / 24 * SR); out[j:j + len(c)] += c[: max(0, len(out) - j)]
    return out
def fall(d=0.6):
    x = tt(d); f = 1400 - 1100 * (x / d)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15 * (x / d) + bp(noise(d), 500, 3000) * 0.3 * (x / d)
def melt(d=1.4):
    x = tt(d); return np.sin(2 * np.pi * (500 - 300 * x / d) * x) * 0.08 * np.exp(-x) + sizzle(d) * 0.6
def roar(d=4.0):
    x = tt(d); s_ = lp(noise(d), 400) * 1.6 + bp(noise(d), 300, 1500) * 0.5
    return fade(s_ * 0.6 * (0.3 + 0.7 * np.minimum(1, x / 0.5)), 0.1, 0.8)
def scratch():
    x = tt(0.35); return 0.5 * np.sin(2 * np.pi * (900 - 2200 * x) * x) * np.exp(-x * 6)
def cash():
    x = tt(0.5); b = np.sin(2*np.pi*2600*x)*np.exp(-x*9)+0.6*np.sin(2*np.pi*3900*x)*np.exp(-x*12)
    return 0.4*b + 0.15*hp(noise(0.5), 3000)*np.exp(-x*30)
def buzz(d=0.6):
    x = tt(d); return 0.25*np.sign(np.sin(2*np.pi*110*x))*fade(np.ones(len(x)),0.01,0.05)
def hiccup():
    x = tt(0.18); return 0.5*bp(noise(0.18),300,1400)*np.exp(-x*30) + 0.3*np.sin(2*np.pi*(500-1500*x)*x)*np.exp(-x*25)
def crowd(d=3.0):
    x = tt(d); n = bp(noise(d), 300, 2500)*0.25
    return n*(0.6+0.4*np.sin(2*np.pi*1.3*x)**2)*fade(np.ones(len(x)),0.3,0.6)
def type_(d=1.5):
    out = np.zeros(int(d*SR)); k = 0.0
    while k < d - 0.05:
        c = hp(noise(0.03), 2000)*np.exp(-tt(0.03)*150)*0.35; i = int(k*SR); out[i:i+len(c)] += c[:len(out)-i]; k += rng.uniform(0.07, 0.16)
    return out
def yawn(d=1.2):
    x = tt(d); return 0.2*np.sin(2*np.pi*(180+60*np.sin(np.pi*x/d))*x)*np.sin(np.pi*x/d)
def jump():
    x = tt(0.3); return 0.35*np.sin(2*np.pi*(300+900*x)*x)*np.exp(-x*8)
def chime():
    x = tt(1.2); return sum(0.18*np.sin(2*np.pi*f*x)*np.exp(-x*3) for f in (1046, 1318, 1568))
def snore(d=2.0):
    x = tt(d); return 0.3*lp(noise(d), 400)*np.clip(np.sin(2*np.pi*0.6*x), 0, 1)

# ---------- realistic foley (stays loud over narration) ----------
def _modes(d, freqs, decays, amps):
    x = tt(d); return sum(a * np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, k, a in zip(freqs, decays, amps))
def knock():
    d = 0.35; x = tt(d)
    body = _modes(d, (190, 330, 560, 910), (28, 34, 45, 60), (1.0, 0.6, 0.35, 0.2))
    tick = bp(noise(d), 600, 3500) * np.exp(-x * 140) * 0.8
    return (body + tick) * 1.0
def bang():
    d = 0.6; x = tt(d)
    body = _modes(d, (95, 160, 260, 420), (14, 18, 24, 32), (1.0, 0.8, 0.5, 0.3))
    rattle_ = bp(noise(d), 1500, 5000) * np.exp(-x * 25) * 0.25
    return (body + lp(noise(d), 500) * np.exp(-x * 30) * 0.8 + rattle_) * 0.7
def rattle(d=0.9):
    out = np.zeros(int(d * SR)); t0 = 0.0
    while t0 < d - 0.06:
        c = _modes(0.06, (2350, 3700, 5200), (90, 110, 130), (0.5, 0.3, 0.2)) + hp(noise(0.06), 3000) * np.exp(-tt(0.06) * 200) * 0.3
        j = int(t0 * SR); out[j:j + len(c)] += c[: len(out) - j] * rng.uniform(0.5, 1.0)
        t0 += rng.uniform(0.045, 0.085)
    clunk_ = _modes(0.3, (140, 300), (20, 30), (0.6, 0.3)); out[: len(clunk_)] += clunk_
    return out * 0.8
def doorcreak(d=2.0):
    out = np.zeros(int(d * SR)); t0 = 0.0
    while t0 < d - 0.03:
        u = t0 / d; rate = 18 + 55 * np.sin(np.pi * u) ** 0.7 + 10 * np.sin(2 * np.pi * 1.3 * t0)
        f0 = 650 + 500 * np.sin(np.pi * u * 0.9)
        c = _modes(0.03, (f0, f0 * 1.9, f0 * 3.1), (120, 150, 190), (1.0, 0.5, 0.25))
        j = int(t0 * SR); out[j:j + len(c)] += c[: len(out) - j] * rng.uniform(0.6, 1.0)
        t0 += 1 / rate * rng.uniform(0.8, 1.2)
    return fade(out * 0.55, 0.05, 0.25)
def doorbreak():
    d = 1.8; x = tt(d); out = np.zeros(int(d * SR))
    out += np.sin(2 * np.pi * (40 + 60 * np.exp(-x * 9)) * x) * np.exp(-x * 4) * 0.9
    out += lp(noise(d), 1200) * np.exp(-x * 6) * 0.7
    for k in range(28):   # wood splinters + debris
        c = bp(noise(0.05), 1500, 6000) * np.exp(-tt(0.05) * 90) * rng.uniform(0.2, 0.7)
        j = int(rng.uniform(0, 1.2) ** 2 * SR); out[j:j + len(c)] += c[: len(out) - j]
    return out * 0.8
def footsteps(d=1.5):
    out = np.zeros(int(d * SR)); t0 = 0.05
    while t0 < d - 0.2:
        c = _modes(0.2, (110, 240), (25, 40), (0.7, 0.3)) + bp(noise(0.2), 800, 3000) * np.exp(-tt(0.2) * 70) * 0.25
        if rng.random() < 0.35: c = c + doorcreak(0.2)[: len(c)] * 0.5
        j = int(t0 * SR); out[j:j + len(c)] += c[: len(out) - j]
        t0 += rng.uniform(0.42, 0.55)
    return out * 0.45
def engine(d=4.0):
    x = tt(d); f = 27 + 1.5 * np.sin(2 * np.pi * 0.3 * x); ph = 2 * np.pi * np.cumsum(f) / SR
    s_ = sum(np.sin(ph * h) / h for h in range(1, 7)) * (0.7 + 0.3 * np.sign(np.sin(ph * 0.5)))
    return fade(lp(s_, 400) * 0.22 + lp(noise(d), 250) * 0.06, 0.4, 0.6)
def carding(d=3.0):
    out = np.zeros(int(d * SR)); t0 = 0.0
    while t0 < d - 0.3:
        c = _modes(0.3, (1175, 2350), (14, 20), (0.25, 0.08)); j = int(t0 * SR); out[j:j + len(c)] += c[: len(out) - j]
        t0 += 0.7
    return out
def clunk():
    d = 0.5; x = tt(d)
    return (_modes(d, (1800, 2900), (30, 45), (0.4, 0.2)) + _modes(d, (120, 210), (12, 18), (0.8, 0.4))) * 0.6
def peephole():
    return (_modes(0.12, (3100, 4700), (60, 80), (0.35, 0.2)) + hp(noise(0.12), 2500) * np.exp(-tt(0.12) * 60) * 0.25) * 1.1
def growl(d=2.0):
    x = tt(d); am = 0.55 + 0.45 * np.sin(2 * np.pi * (24 + 6 * np.sin(2 * np.pi * 0.7 * x)) * x)
    s_ = (lp(noise(d), 380) * 1.4 + np.sin(2 * np.pi * (70 + 10 * np.sin(2 * np.pi * 0.5 * x)) * x) * 0.4) * am
    return fade(s_ * 0.55 * np.sin(np.pi * x / d) ** 0.6, 0.2, 0.4)
def tvon():
    d = 1.2; x = tt(d)
    return fade(np.sin(2 * np.pi * 15700 * x) * 0.03 + _modes(d, (60, 120), (8, 12), (0.5, 0.2)) + hp(noise(d), 2000) * np.exp(-x * 4) * 0.2, 0.005, 0.3)
def siren(d=2.0):
    x = tt(d); f = 330 + 330 * np.sin(np.pi * np.minimum(1, x / d)) ** .8
    ph = 2 * np.pi * np.cumsum(f) / SR; return fade(lp(sum(np.sin(ph * h) / h for h in (1, 2, 3, 5)), 2600) * .2, .15, .4)
def servo(d=1.0):
    x = tt(d); f = 140 + 160 * (x / d); return fade(lp(saw(1, d) * 0 + np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 1500) * .1 + bp(noise(d), 1800, 4000) * .05, .05, .1)
def lock():
    x = tt(.7); b = np.sign(np.sin(2 * np.pi * 740 * x)) * (np.sin(2 * np.pi * 8.5 * x) > 0); return fade(lp(b, 3500) * .16, .005, .05)
def cheer(d=4.0):
    x = tt(d); o = bp(noise(d), 500, 2600) * .3 * (.8 + .2 * np.sin(2 * np.pi * 5 * x))
    for k in range(int(d * 26)):
        c = clap() * rng.uniform(.15, .4); j = int(rng.uniform(0, d - .3) * SR); o[j:j + len(c)] += c
    return fade(o, .15, .8)
def swish():
    x = tt(.28); return bp(noise(.28), 900, 5200) * np.sin(np.pi * x / .28) ** 2 * .3
FX_NEW = dict(swish=swish, siren=lambda d: siren(d)*.55, servo=lambda d: servo(d)*.4, lock=lambda: lock()*.7, cheer=lambda d: cheer(d)*.5)
HARD = {"siren", "servo", "lock", "cheer", "knock", "bang", "rattle", "doorcreak", "doorbreak", "clunk", "peephole", "growl", "tvon", "footsteps"}
FX = dict(rumble=rumble, lava=lava, clap=clap, fire=fire, hiss=hiss, projector=projector, fall=fall, melt=melt, roar=roar, scratch=scratch, cash=cash, buzz=buzz, hiccup=hiccup, crowd=crowd, type=type_, yawn=yawn, jump=jump, chime=chime, snore=snore, ticking=ticking, warp=warp, stretch=stretch, boing=boing, relief=relief, slowdown=slowdown, boom=boom, hit=hit, stamp=stamp, whoosh=whoosh, riser=riser, wind=wind, thunder=thunder, alarm=alarm, heartbeat=heartbeat,
          count=count, thud=lambda: thud() * .6, crack=crack, glass=glass, freeze=freeze, radio=radio, static=static, cut=cut, flatline=flatline,
          creak=creak, zap=zap, splash=splash, drone=drone, sizzle=sizzle, gulp=gulp, pop=pop, ding=ding,
          knock=knock, bang=bang, rattle=rattle, doorcreak=doorcreak, doorbreak=doorbreak, footsteps=footsteps, engine=engine, carding=carding, clunk=clunk, peephole=peephole, growl=growl, tvon=tvon)
FX.update(FX_NEW)
sfx = np.zeros(N); sfx_hard = np.zeros(N)
for at, kind, dur in EVENTS:
    f = FX[kind]
    sig = f(dur) if dur and f.__code__.co_argcount else f()
    put(sfx_hard if kind in HARD else sfx, np.asarray(sig, dtype=float), at)

music *= 1 - 0.35 * np.clip(env * 5, 0, 1)   # extra ducking under the voice
sfx *= 1 - 0.68 * np.clip(env * 5, 0, 1)   # effects step back while the narrator talks
sfx_hard *= 1 - 0.62 * np.clip(env * 5, 0, 1)   # action foley stays up front
import sys
MG = 0.0 if 'nomusic' in sys.argv else 0.8
mix = voice_proc * 1.0 + music * MG + sfx * 0.5 + sfx_hard * 0.62
gain = np.ones(N)
mix = mix / np.abs(mix).max() * 0.89
np.savez("audio/stems.npz", v=voice_proc[::8], m=(music*0.8)[::8], s=(sfx*0.5+sfx_hard*0.62)[::8])
st = np.stack([mix, mix], axis=1)
with wave.open("audio/mix_nomusic.wav" if MG == 0 else "audio/mix.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print(f"mix {TOTAL:.2f}s, {len(EVENTS)} sfx events")
