"""Партитура щелчков: WAV из синтезированных кликов мыши.

Чистый Python, без пакетов: белый шум с экспоненциальным затуханием —
короткий «щелчок». Ритм: одиночные удары и два двойных клика.

    python3 atlas/samples/mouse_score.py
"""
import math
import random
import struct
import wave
from pathlib import Path

SR = 22050
OUT = Path(__file__).resolve().parents[2] / "assets" / "mouse-clicks.wav"

# (время старта, амплитуда): два двойных клика — пары с малым интервалом
HITS = [
    (0.00, 0.90), (0.42, 0.65), (0.95, 0.85), (1.70, 0.60),
    (2.35, 0.90), (2.47, 0.55),                      # двойной клик
    (3.20, 0.70), (3.95, 0.88), (4.60, 0.62),
    (5.25, 0.90), (5.36, 0.58), (5.47, 0.50),        # тройной — «зажал»
    (6.30, 0.85), (7.05, 0.75),
]
CLICK_DUR = 0.045
TOTAL = 7.6


def click_buffer(amp):
    n = int(CLICK_DUR * SR)
    rng = random.Random(int(amp * 1e6))
    buf = []
    prev = 0.0
    for i in range(n):
        t = i / n
        noise = rng.uniform(-1.0, 1.0)
        # разность соседних отсчётов = резкий высокочастотный «щелчок»
        diff = noise - prev
        prev = noise
        env = math.exp(-t * 9.0) * (1.0 - t)
        buf.append(diff * env * amp * 0.75)
    return buf


def main():
    total_n = int(TOTAL * SR)
    mix = [0.0] * total_n
    for start, amp in HITS:
        buf = click_buffer(amp)
        i0 = int(start * SR)
        for j, s in enumerate(buf):
            if i0 + j < total_n:
                mix[i0 + j] += s
    peak = max(abs(s) for s in mix) or 1.0
    scale = 0.85 / peak
    frames = b"".join(
        struct.pack("<h", int(max(-1.0, min(1.0, s * scale)) * 32767))
        for s in mix
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(OUT), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(frames)
    print(f"written {OUT} {OUT.stat().st_size} bytes, {TOTAL}s, {len(HITS)} hits")


if __name__ == "__main__":
    main()
