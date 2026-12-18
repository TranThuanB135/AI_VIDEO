# -*- coding: utf-8 -*-
"""Tự tạo tiếng modem quay số (Claude mây, 18/12/2026). Không dùng bản ghi của ai.
Chạy:  python am_thanh_modem.py <thư mục ra>  → modem_ngan.wav (~2,4 s, phát sau câu 1), modem_nen.wav (~6 s, nền nhỏ dưới câu 3, tùy chọn)
Chỉ cần numpy. Mono 44,1 kHz, 16 bit.
"""
import os
import sys
import wave

import numpy as np

SR = 44100
rng = np.random.default_rng(1260)

DTMF = {'1': (697, 1209), '2': (697, 1336), '6': (770, 1477), '0': (941, 1336)}


def t(sec):
    return np.arange(int(sec * SR)) / SR


def ramp(x, ms=6):
    n = min(len(x) // 2, int(SR * ms / 1000))
    if n:
        w = np.linspace(0, 1, n)
        x[:n] *= w
        x[-n:] *= w[::-1]
    return x


def silence(sec):
    return np.zeros(int(sec * SR))


def dial(number, on=0.09, off=0.06):
    out = []
    for d in number:
        lo, hi = DTMF[d]
        tt = t(on)
        out += [ramp(0.5 * np.sin(2 * np.pi * lo * tt) + 0.5 * np.sin(2 * np.pi * hi * tt)), silence(off)]
    return np.concatenate(out)


def answer_tone(sec=0.55, f=2100.0, rev=0.45):
    tt = t(sec)
    phase = np.pi * np.floor(tt / rev)
    return ramp(0.8 * np.sin(2 * np.pi * f * tt + phase))


def fsk_burst(sec=0.4, baud=300, f0=1300.0, f1=2100.0):
    n = int(sec * SR)
    bits = rng.integers(0, 2, int(sec * baud) + 1)
    f = np.where(np.repeat(bits, SR // baud + 1)[:n] == 1, f1, f0)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return ramp(0.6 * np.sin(ph))


def probe(sec=0.3):
    tt = t(sec)
    fs = np.arange(150, 3750, 150)
    fs = fs[(fs != 900) & (fs != 1200) & (fs != 1800) & (fs != 2400)]
    x = sum(np.sin(2 * np.pi * f * tt + rng.uniform(0, 2 * np.pi)) for f in fs)
    return ramp(0.9 * x / np.max(np.abs(x)))


def band_noise(sec, lo=300.0, hi=3400.0):
    n = int(sec * SR)
    spec = np.fft.rfft(rng.normal(size=n))
    fr = np.fft.rfftfreq(n, 1 / SR)
    spec[(fr < lo) | (fr > hi)] = 0
    x = np.fft.irfft(spec, n)
    return ramp(0.8 * x / np.max(np.abs(x)), ms=40)


def phone_line(x):
    spec = np.fft.rfft(x)
    fr = np.fft.rfftfreq(len(x), 1 / SR)
    spec[(fr < 300) | (fr > 3400)] *= 0.05
    y = np.fft.irfft(spec, len(x)) + 0.01 * rng.normal(size=len(x))
    return np.tanh(1.6 * y) / np.tanh(1.6)


def save(path, x, peak=0.85):
    x = peak * x / (np.max(np.abs(x)) + 1e-9)
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print('%s  %.2f giây' % (path, len(x) / SR))


def main(out):
    os.makedirs(out, exist_ok=True)
    ngan = np.concatenate([dial('1260', 0.08, 0.04), silence(0.08), answer_tone(0.5),
                           fsk_burst(0.35), probe(0.25), band_noise(0.75)])
    save(os.path.join(out, 'modem_ngan.wav'), phone_line(ngan))
    nen = np.concatenate([answer_tone(1.0), fsk_burst(0.8), probe(0.5), fsk_burst(0.6), band_noise(3.1)])
    save(os.path.join(out, 'modem_nen.wav'), phone_line(nen), peak=0.6)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
