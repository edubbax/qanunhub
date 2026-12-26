"""Original sound for the videos, synthesized from code: a quiet bed of music plus effects placed on the animation's own events."""
import json, os, subprocess, sys, zlib
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, sosfilt

SR = 48000
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
# chord roots and shapes (MIDI): warm, unhurried progressions
SONGS = [
    (90, 50, [(0, (0, 4, 7, 11)), (9, (0, 3, 7, 10)), (5, (0, 4, 7, 11)), (7, (0, 5, 7, 12))]),
    (84, 53, [(0, (0, 3, 7, 10)), (8, (0, 4, 7, 11)), (3, (0, 4, 7, 12)), (10, (0, 4, 7, 14))]),
    (96, 48, [(5, (0, 4, 7, 11)), (7, (0, 4, 7, 9)), (4, (0, 3, 7, 10)), (9, (0, 3, 7, 12))]),
    (88, 51, [(2, (0, 3, 7, 10)), (7, (0, 4, 7, 10)), (0, (0, 4, 7, 11)), (9, (0, 3, 7, 10))]),
]


def add(buf, at, x, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i < 0: x, i = x[-i:], 0
    n = min(len(x), buf.shape[1] - i)
    if n > 0:
        buf[0, i:i + n] += x[:n] * gain * np.sqrt((1 - pan) / 2) * 1.414
        buf[1, i:i + n] += x[:n] * gain * np.sqrt((1 + pan) / 2) * 1.414


T = lambda d: np.arange(int(d * SR)) / SR


def pluck(f, d=1.4, bright=.5):
    t = T(d); a = np.minimum(1, t / .004)
    return a * (np.sin(2 * np.pi * f * t) * np.exp(-t * 3.6) + bright * .5 * np.sin(2 * np.pi * 2.001 * f * t) * np.exp(-t * 7) + bright * .22 * np.sin(2 * np.pi * 4.02 * f * t) * np.exp(-t * 16))


def bell(f, d=2.2):
    t = T(d); a = np.minimum(1, t / .003)
    return a * sum(g * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, g, k in ((1, 1, 2.2), (2.0, .45, 3.4), (3.01, .2, 5.5), (5.4, .09, 10)))


def pad(f, d, rng):
    t = T(d); env = np.minimum(1, t / 1.1) * np.minimum(1, (d - t) / 1.3)
    return np.clip(env, 0, 1) * sum(g * np.sin(2 * np.pi * f * h * (1 + det) * t + rng.uniform(0, 6.28)) for h, g in ((1, 1), (2, .28), (3, .1)) for det in (-.0019, .0021)) / 2


def noise(d, lo, hi, rng):
    return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), rng.standard_normal(int(d * SR)))


def whoosh(rng):
    d = .62; t = T(d); out = 0
    for i, (lo, hi) in enumerate(((250, 700), (700, 1700), (1700, 4200))):
        out = out + noise(d, lo, hi, rng) * np.exp(-((t - .2 - .07 * i) / .11) ** 2) * (1, .7, .35)[i]
    return out


def tap(rng):
    t = T(.12); f = rng.choice([520, 585, 660])
    return np.sin(2 * np.pi * (f * t + 26 * np.exp(-t * 60) / 60 * -6)) * np.exp(-t * 46) + .12 * noise(.12, 2500, 7000, rng) * np.exp(-t * 130)


def tick(f, rng):
    t = T(.09)
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 75) + .3 * noise(.09, 3000, 9000, rng) * np.exp(-t * 170)


def make(meta, seed, out):
    rng = np.random.default_rng(seed); dur = meta['total']; n = int((dur + .02) * SR)
    music, fx = np.zeros((2, n)), np.zeros((2, n))
    ev = meta['events']
    if meta['mood'] == 'mem':  # a held, quiet chord and nothing else
        for i, m in enumerate((38, 45, 50, 53, 57)):
            t = T(dur); env = np.minimum(1, t / 3) * np.minimum(1, (dur - t) / 2.5) * (.85 + .15 * np.sin(2 * np.pi * t / 5 + i))
            add(music, 0, env * sum(np.sin(2 * np.pi * hz(m) * (1 + d) * t + i) for d in (-.0015, .0015)), .12 / (1 + i * .25), (-.4, .4, -.2, .3, 0)[i])
        add(music, 1.2, bell(hz(62), 5), .06); add(music, 5.2, bell(hz(57), 4), .05)
        lufs = -21
    else:
        bpm, key, chords = SONGS[seed % len(SONGS)]; key += (0, 2, -2, 3)[seed // 4 % 4]
        beat = 60 / bpm; bar = 4 * beat; b = 0
        while b * bar < dur:
            root, shape = chords[b % 4]; at = b * bar; r = key + root - (12 if root > 6 else 0)
            for j, s in enumerate(shape):
                add(music, at - .25, pad(hz(r + 12 + s), bar + 1.3, rng), .03, (-.5, .5, -.25, .3)[j])
            for q, g in ((0, 1), (2.5, .55)):
                t = T(.9); add(music, at + q * beat, np.sin(2 * np.pi * hz(r - 12 if r > 45 else r) * t) * np.minimum(1, t / .01) * np.exp(-t * 3), .2 * g)
            tones = [r + 24 + s for s in shape]; pat = rng.permutation(4)
            for e in range(8):
                if rng.random() < (.92 if e % 2 == 0 else .5):
                    add(music, at + e * beat / 2 + (.012 if e % 2 else 0), pluck(hz(tones[pat[e % 4]] + (12 if e == 6 else 0)), bright=.45), .09 * (1 if e % 4 == 0 else .72), rng.uniform(-.55, .55))
            for q in (1, 3):
                t = T(.07); add(music, at + q * beat, noise(.07, 5000, 11000, rng) * np.exp(-t * 60), .028, .2)
            b += 1
        t = np.arange(n) / SR; duck = np.ones(n)
        ticks = [a for a, k in ev if k in ('tick', 'tock')]
        if ticks:
            duck -= .5 * np.clip((t - ticks[0] + .4) / .4, 0, 1) * np.clip((ticks[-1] + 1.9 - t) / .5, 0, 1)
        music *= duck * np.minimum(1, t / .25) * np.clip((dur - t) / 1.1, 0, 1)
        scale = [key + 24 + s for s in (0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28)]
        for at, k in ev:
            if k == 'whoosh': add(fx, at, whoosh(rng), .16)
            elif k == 'tap': add(fx, at, tap(rng), .16, rng.uniform(-.3, .3))
            elif k == 'tick': add(fx, at, tick(1500, rng), .42)
            elif k == 'tock': add(fx, at, tick(1900, rng), .5)
            elif k == 'rise':
                for i, s in enumerate((0, 4, 7, 12)): add(fx, at + i * .07, pluck(hz(key + 24 + s), .9, .8), .1, -.3 + .2 * i)
            elif k.startswith('pluck'):  # one step higher with every fact
                for i, q in enumerate((0, 2, 4)): add(fx, at + i * .06, pluck(hz(scale[(int(k[5:]) or 4) + q]), 1.0, .8), .12, -.25 + .25 * i)
            elif k == 'ding':
                for i, s in enumerate((4, 12)): add(fx, at + i * .11, bell(hz(key + 24 + s)), .2, (-.2, .2)[i])
            elif k == 'end':
                for i, s in enumerate((0, 7, 12, 16)): add(fx, at + i * .06, bell(hz(key + 24 + s)), .1, (-.4, .4, -.2, .2)[i])
            elif k.startswith('step'): add(fx, at, pluck(hz(scale[int(k[4:])]), .8, .8), .12, -.4 + .8 * int(k[4:]) / 12)
        lufs = -16
    tr = T(1.5); ir = np.random.default_rng(7).standard_normal((2, len(tr))) * np.exp(-tr * 4.2) * np.minimum(1, tr / .012)
    ir = sosfilt(butter(2, [250, 5200], 'band', fs=SR, output='sos'), ir); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
    dry = music + fx
    mix = dry + .3 * np.stack([fftconvolve(dry[c], ir[c])[:n] for c in (0, 1)])
    mix = np.tanh(mix / np.abs(mix).max() * 1.15) * .8
    mix[:, -int(.05 * SR):] *= np.linspace(1, 0, int(.05 * SR))
    wavfile.write(out, SR, (mix.T * 32767).astype(np.int16))
    return lufs


def mux(video, meta, seed, dst):
    wav = dst + '.wav'; lufs = make(json.load(open(meta)), seed, wav)
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', wav, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    now = float(e.rsplit('I:', 1)[1].split('LUFS')[0])
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'volume={lufs - now:.2f}dB,alimiter=limit=0.84:level=false', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-shortest', '-movflags', '+faststart', dst], check=True)
    os.remove(wav)
