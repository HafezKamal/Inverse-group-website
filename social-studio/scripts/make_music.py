#!/usr/bin/env python3
"""
Generates an ORIGINAL, royalty-free background track in the style that is
trending on architecture / interior Reels & TikToks: minimal "luxury"
deep-house — warm 7th-chord pads, soft four-on-the-floor kick with sidechain
pumping, airy hats and a round sub bass. 100 % synthesized here, so it is
safe to use on any platform with no copyright claims.

  python3 scripts/make_music.py --seconds 40 --bpm 118 --out music/inverse_luxe.wav   (also writes inverse_luxe.m4a)
"""
import argparse
import shutil
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 48000

# Am9 - Fmaj9 - Cmaj9 - G6/B  (warm, "golden hour" progression)
CHORDS = [
    [57, 60, 64, 67, 71],
    [53, 57, 60, 64, 67],
    [48, 55, 59, 62, 64],
    [47, 55, 59, 62, 64],
]
BASS = [45, 41, 36, 43]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def pad(freq, n, rng):
    t = np.arange(n) / SR
    s = np.zeros(n)
    for det in (-0.12, 0.0, 0.11):  # detuned saw-ish via few harmonics
        f = freq * 2 ** (det / 12)
        ph = rng.uniform(0, 2 * np.pi)
        for k in range(1, 7):
            s += np.sin(2 * np.pi * f * k * t + ph * k) / k ** 1.6
    env = np.minimum(1, t / 0.9) * np.minimum(1, (t[::-1]) / 0.6)
    return s * env


def kick(n):
    t = np.arange(n) / SR
    f = 48 + 90 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)


def hat(n, rng):
    noise = rng.normal(0, 1, n)
    noise = np.diff(noise, prepend=0)  # crude high-pass
    return noise * np.exp(-np.arange(n) / SR * 60)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seconds", type=float, default=40)
    p.add_argument("--bpm", type=float, default=118)
    p.add_argument("--out", default="music/inverse_luxe.wav")
    p.add_argument("--seed", type=int, default=7)
    a = p.parse_args()
    rng = np.random.default_rng(a.seed)

    beat = 60 / a.bpm
    bar = 4 * beat
    total = int(a.seconds * SR)
    L = np.zeros(total)   # pads + bass (these get the sidechain pump)
    R = np.zeros(total)
    dL = np.zeros(total)  # drums (never ducked)
    dR = np.zeros(total)
    side = np.ones(total)

    nbars = int(np.ceil(a.seconds / bar))
    for b in range(nbars):
        start = int(b * bar * SR)
        n = min(int(bar * SR), total - start)
        if n <= 0:
            break
        c = b % 4
        chord = sum(pad(hz(m), n, rng) for m in CHORDS[c]) * 0.035
        L[start:start + n] += chord * 0.9
        R[start:start + n] += np.roll(chord, 180) * 0.9  # Haas width
        # sub bass: plays from bar 2
        if b >= 1:
            t = np.arange(n) / SR
            bs = np.sin(2 * np.pi * hz(BASS[c]) * t) * 0.22
            bs *= np.minimum(1, t / 0.05) * np.minimum(1, (t[::-1]) / 0.1)
            L[start:start + n] += bs
            R[start:start + n] += bs
        for q in range(4):
            s = start + int(q * beat * SR)
            if s >= total:
                break
            # kick from bar 3 (intro breathes first)
            if b >= 2:
                kn = min(int(0.45 * SR), total - s)
                k = kick(kn) * 0.55
                dL[s:s + kn] += k
                dR[s:s + kn] += k
                dn = min(int(beat * SR), total - s)
                env = 1 - 0.55 * np.exp(-np.arange(dn) / SR * 9)
                side[s:s + dn] = np.minimum(side[s:s + dn], env)
            # off-beat hats from bar 2
            if b >= 1:
                hs = s + int(beat * SR / 2)
                hn = min(int(0.08 * SR), total - hs)
                if hn > 0:
                    h = hat(hn, rng) * 0.035
                    dL[hs:hs + hn] += h * 0.8
                    dR[hs:hs + hn] += h * 1.2

    # sidechain: pads and bass breathe around the kick, drums stay punchy
    L = L * side + dL
    R = R * side + dR
    # gentle master warmth + fades
    fade_in = int(1.5 * SR)
    fade_out = int(3 * SR)
    env = np.ones(total)
    env[:fade_in] = np.linspace(0, 1, fade_in)
    env[-fade_out:] = np.linspace(1, 0, fade_out)
    L, R = np.tanh(L * 1.4) * env, np.tanh(R * 1.4) * env
    peak = max(np.abs(L).max(), np.abs(R).max()) or 1
    st = np.stack([L, R], 1) / peak * 0.89
    pcm = (st * 32767).astype(np.int16)

    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("wrote", a.out, f"{a.seconds:.0f}s @ {a.bpm} BPM")
    # also a small AAC copy, which make_reel.py uses by default
    m4a = str(Path(a.out).with_suffix(".m4a"))
    if shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", a.out,
                        "-c:a", "aac", "-b:a", "320k", m4a], check=True)
        print("wrote", m4a)


if __name__ == "__main__":
    main()
