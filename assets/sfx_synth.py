"""sfx_synth.py: cartoon sound effects synthesized from scratch (no samples, no licence).

For the Then-vs-Now comedy lane. Each function returns a mono float32 numpy array at
SR=48000, peak roughly -6 dBFS before mixing. mix_cues() lays cues over a voice wav at
absolute times (seconds) and writes the result; finish.py then loudnorms the mix.

    from sfx_synth import knock, boing, sad_trombone, mix_cues
    mix_cues("story/voice.wav", [(4.31, knock(), 0.9), (9.8, sad_trombone(), 0.7)],
             "story/voice_sfx.wav")

Asset library for the lane: add new effects here, push to github.com/kenyot-dev/man
under assets/ together with props_us.py.
"""
import math
import numpy as np

SR = 48000
_rng = np.random.default_rng(7)


def _t(dur):
    return np.arange(int(dur * SR)) / SR


def _env(n, attack=0.004, decay=None):
    e = np.ones(n)
    a = max(1, int(attack * SR))
    e[:a] = np.linspace(0, 1, a)
    if decay:
        e *= np.exp(-np.arange(n) / (decay * SR))
    return e


def _lowpass(x, coeff):
    """one-pole lowpass; coeff 0..1 (higher = brighter). coeff may be an array."""
    y = np.empty_like(x)
    acc = 0.0
    if np.isscalar(coeff):
        for i, v in enumerate(x):
            acc += coeff * (v - acc)
            y[i] = acc
    else:
        for i, v in enumerate(x):
            acc += coeff[i] * (v - acc)
            y[i] = acc
    return y


def _norm(x, peak=0.5):
    m = np.max(np.abs(x)) or 1.0
    return (x / m * peak).astype(np.float32)


def knock(times=3, gap=0.22):
    """wooden door knock: damped low sine + click, repeated."""
    one_dur = 0.16
    t = _t(one_dur)
    one = (np.sin(2 * np.pi * 165 * t) * 0.9 + np.sin(2 * np.pi * 330 * t) * 0.35) * _env(len(t), decay=0.045)
    click = _lowpass(_rng.standard_normal(len(t)), 0.25) * _env(len(t), decay=0.008) * 0.7
    one = one + click
    out = np.zeros(int((gap * (times - 1) + one_dur) * SR))
    for i in range(times):
        s = int(i * gap * SR)
        out[s:s + len(one)] += one
    return _norm(out, 0.62)


def pop(pitch=1.0):
    t = _t(0.11)
    f = 620 * pitch * np.exp(-t * 16) + 130 * pitch
    ph = np.cumsum(f) / SR
    return _norm(np.sin(2 * np.pi * ph) * _env(len(t), decay=0.035), 0.5)


def boing(pitch=1.0, dur=0.42):
    t = _t(dur)
    f = (300 * pitch) * np.exp(-t * 3.2) + 70
    wob = 1 + 0.55 * np.sin(2 * np.pi * 26 * t) * np.exp(-t * 7)
    ph = np.cumsum(f * wob) / SR
    return _norm(np.sin(2 * np.pi * ph) * _env(len(t), decay=0.16), 0.5)


def whoosh(dur=0.4, up=True):
    n = int(dur * SR)
    x = _rng.standard_normal(n)
    sweep = np.linspace(0.02, 0.5, n) if up else np.linspace(0.5, 0.02, n)
    y = _lowpass(x, sweep)
    y = y - _lowpass(y, 0.04)                      # crude bandpass
    bell = np.sin(np.pi * np.arange(n) / n) ** 1.5
    return _norm(y * bell, 0.42)


def ding(freq=1568.0, dur=0.55):
    t = _t(dur)
    x = np.sin(2 * np.pi * freq * t) + 0.4 * np.sin(2 * np.pi * freq * 2.76 * t)
    return _norm(x * _env(len(t), decay=0.16), 0.4)


def sad_trombone():
    """wah wah wah wahhh: four descending gliss notes, sawtooth-ish."""
    notes = [(233.1, 0.34), (220.0, 0.34), (207.7, 0.34), (196.0, 0.85)]
    parts = []
    for f0, dur in notes:
        t = _t(dur)
        f = f0 * (1.06 - 0.12 * (t / dur))                       # slide down into the note
        vib = 1 + 0.008 * np.sin(2 * np.pi * 5.5 * t)
        ph = np.cumsum(f * vib) / SR
        x = sum(np.sin(2 * np.pi * ph * k) / k for k in (1, 2, 3, 4))
        x = _lowpass(x, 0.22)
        e = _env(len(t), attack=0.05)
        e[-int(0.06 * SR):] *= np.linspace(1, 0.25, int(0.06 * SR))
        parts.append(x * e)
    return _norm(np.concatenate(parts), 0.42)


def shutter():
    """camera shutter: two hard clicks."""
    out = np.zeros(int(0.22 * SR))
    for off in (0.0, 0.11):
        n = int(0.05 * SR)
        click = _lowpass(_rng.standard_normal(n), 0.65) * _env(n, decay=0.012)
        s = int(off * SR)
        out[s:s + n] += click
    return _norm(out, 0.55)


def splat():
    n = int(0.3 * SR)
    x = _lowpass(_rng.standard_normal(n), np.linspace(0.4, 0.03, n))
    t = _t(0.3)
    thump = np.sin(2 * np.pi * (140 * np.exp(-t * 9) + 55) * t) * _env(n, decay=0.07)
    return _norm(x * _env(n, decay=0.06) + thump, 0.55)


def scratch(dur=0.5):
    """record scratch / freeze: chopped filtered noise."""
    n = int(dur * SR)
    x = _lowpass(_rng.standard_normal(n), 0.35)
    chop = (np.sin(2 * np.pi * np.linspace(9, 26, n) * np.arange(n) / SR) > 0).astype(float)
    chop = _lowpass(chop, 0.08)
    return _norm(x * chop * _env(n, decay=0.3), 0.4)


def patter(dur=0.85):
    """cartoon running feet: soft knocks accelerating."""
    out = np.zeros(int(dur * SR))
    t = 0.0
    gap = 0.16
    while t < dur - 0.08:
        n = int(0.07 * SR)
        tt = _t(0.07)
        step = np.sin(2 * np.pi * 210 * tt) * _env(n, decay=0.02)
        s = int(t * SR)
        out[s:s + n] += step
        t += gap
        gap *= 0.82
    return _norm(out, 0.45)


def crunch(times=4):
    out = np.zeros(int(0.75 * SR))
    for i in range(times):
        n = int(0.09 * SR)
        x = _lowpass(_rng.standard_normal(n), 0.5) * _env(n, decay=0.025)
        s = int((0.05 + i * 0.17) * SR)
        out[s:s + n] += x
    return _norm(out, 0.45)


def bloop(pitch=1.0):
    t = _t(0.14)
    f = (420 * pitch) * np.exp(t * 5.5)
    ph = np.cumsum(f) / SR
    return _norm(np.sin(2 * np.pi * ph) * _env(len(t), decay=0.06), 0.38)


def crumple():
    """paper trash: irregular noise bursts."""
    out = np.zeros(int(0.45 * SR))
    for off, ln in ((0.0, 0.12), (0.1, 0.08), (0.2, 0.14), (0.32, 0.09)):
        n = int(ln * SR)
        x = _lowpass(_rng.standard_normal(n), 0.45) * _env(n, decay=ln * 0.4)
        s = int(off * SR)
        out[s:s + n] += x
    return _norm(out, 0.45)


def question_ding():
    a, b = ding(1046.5, 0.3), ding(1568.0, 0.5)
    out = np.zeros(int(0.16 * SR) + len(b))
    out[:len(a)] += a
    out[int(0.16 * SR):] += b
    return _norm(out, 0.4)


def mix_cues(voice_path, cues, out_path):
    """cues: list of (start_seconds, samples, gain). Writes 48k mono wav, soft-clipped."""
    import soundfile as sf
    voice, sr = sf.read(voice_path, dtype="float32")
    if voice.ndim > 1:
        voice = voice.mean(axis=1)
    assert sr == SR, f"voice sr {sr} != {SR}"
    mix = voice.copy()
    for start, samples, gain in cues:
        s = int(start * SR)
        end = min(len(mix), s + len(samples))
        if end > s:
            mix[s:end] += samples[:end - s] * gain
    mix = np.tanh(mix * 1.05) / np.tanh(1.05)     # gentle ceiling, voice stays on top
    sf.write(out_path, mix, SR, subtype="PCM_16")
    return out_path
