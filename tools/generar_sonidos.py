#!/usr/bin/env python3
"""Sintetiza los efectos de sonido provisionales del prototipo (WAV mono, 22 kHz).

Uso (desde la raíz del proyecto):  python3 tools/generar_sonidos.py
"""
import math
import os
import random
import struct
import wave

SR = 22050
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "sfx")
rng = random.Random(4)
TAU = 2 * math.pi


def save(name, xs, gain=0.8):
    os.makedirs(OUT, exist_ok=True)
    peak = max(1e-9, max(abs(x) for x in xs))
    k = gain / peak
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x * k)) * 32767)) for x in xs))


def synth(dur, freq, amp, harm=((1, 1.0),), vib=0.0, vibf=6.0):
    out, ph = [], 0.0
    for i in range(int(dur * SR)):
        t = i / SR
        f = freq(t) if callable(freq) else freq
        f *= 1 + vib * math.sin(TAU * vibf * t)
        ph += TAU * f / SR
        a = amp(t) if callable(amp) else amp
        out.append(a * sum(h_a * math.sin(ph * h) for h, h_a in harm))
    return out


def adsr(dur, a=0.01, r=0.08):
    return lambda t: min(1.0, t / a) * min(1.0, max(0.0, dur - t) / r)


def expdec(k, a=0.003):
    return lambda t: min(1.0, t / a) * math.exp(-k * t)


def silence(d):
    return [0.0] * int(d * SR)


def mix_at(base, add, at, gain=1.0):
    i0 = int(at * SR)
    if len(base) < i0 + len(add):
        base = base + [0.0] * (i0 + len(add) - len(base))
    for i, x in enumerate(add):
        base[i0 + i] += x * gain
    return base


def noise(d):
    return [rng.uniform(-1, 1) for _ in range(int(d * SR))]


def lowpass(xs, alpha):
    y, out = 0.0, []
    for i, x in enumerate(xs):
        a = alpha(i / SR) if callable(alpha) else alpha
        y += a * (x - y)
        out.append(y)
    return out


def seamless(xs, fade):
    """Funde el final con el principio para que el bucle no haga clic."""
    n = int(fade * SR)
    body, tail = xs[:-n], xs[-n:]
    for i in range(n):
        t = i / n
        body[i] = body[i] * t + tail[i] * (1 - t)
    return body


def main():
    step = synth(0.09, lambda t: 150 - 600 * t, expdec(45))
    step = mix_at(step, [x * math.exp(-80 * i / SR) for i, x in enumerate(lowpass(noise(0.05), 0.3))], 0, .5)
    save("step", step, .45)

    notes = [523.25, 659.25, 783.99, 1046.5, 1174.66]
    for i, f in enumerate(notes, 1):
        save(f"beep{i}", synth(0.16, f, adsr(.16, .005, .07), ((1, 1), (3, .25), (5, .08))), .55)

    hm = synth(.22, lambda t: 330 - 80 * t, adsr(.22, .02, .06), ((1, 1), (2, .45), (3, .2)), vib=.02)
    hm += silence(.05)
    hm += synth(.32, lambda t: 260 + 520 * t * t, adsr(.32, .02, .1), ((1, 1), (2, .45), (3, .2)), vib=.025)
    save("hmm", hm, .6)

    happy = []
    for f in [523.25, 659.25, 783.99, 1046.5, 1318.5]:
        happy += synth(.085, f, adsr(.085, .004, .04), ((1, 1), (2, .3), (3, .1)))
    chord = [0.0] * int(.5 * SR)
    for f in (783.99, 1046.5, 1318.5):
        chord = mix_at(chord, synth(.5, f, expdec(5), ((1, 1), (2, .3))), 0, .5)
    save("happy", happy + chord, .55)

    gig = []
    for i in range(6):
        b = 640 + i * 45 + rng.uniform(-40, 40)
        gig += synth(.07, lambda t, b=b: b + 4200 * t, adsr(.07, .005, .03), ((1, 1), (2, .25)), vib=.05, vibf=30)
        gig += silence(.035)
    save("giggle", gig, .55)

    save("boing", synth(.45, lambda t: 120 + 380 * math.exp(-6 * t), expdec(5.5), ((1, 1), (2, .2)),
                        vib=.08, vibf=14), .6)

    hiss = noise(2.4)
    lp = lowpass(hiss, .35)
    hp = [a - b for a, b in zip(hiss, lowpass(hiss, .05))]
    hiss = [(a * .6 + b * .4) * (1 + .15 * math.sin(TAU * 2.5 * i / SR)) for i, (a, b) in enumerate(zip(hp, lp))]
    save("hiss", seamless(hiss, .4), .5)

    clank = [0.0] * int(.5 * SR)
    for f, a, k in [(523, 1, 9), (1287, .6, 12), (2177, .45, 15), (3301, .3, 20), (4410, .2, 26)]:
        clank = mix_at(clank, synth(.5, f, expdec(k)), 0, a)
    clank = mix_at(clank, [x * math.exp(-120 * i / SR) for i, x in enumerate(noise(.04))], 0, .7)
    save("clank", clank, .6)

    sparkle = [0.0] * int(.8 * SR)
    for _ in range(10):
        sparkle = mix_at(sparkle, synth(.3, rng.uniform(1800, 3600), expdec(16)), rng.uniform(0, .45),
                         rng.uniform(.4, 1))
    save("sparkle", sparkle, .4)

    pickup = synth(.22, lambda t: 500 + 2600 * t, adsr(.22, .005, .08), ((1, 1), (2, .2)))
    save("pickup", mix_at(pickup, sparkle[: int(.6 * SR)], .12, .5), .55)

    d = 1.3
    wh = lowpass(noise(d), lambda t: .02 + .3 * math.sin(math.pi * t / d) ** 2)
    save("whoosh", [x * math.sin(math.pi * i / SR / d) ** 2 for i, x in enumerate(wh)], .6)

    hum = synth(3.0, 55, lambda t: 1 + .15 * math.sin(TAU * t / 3), ((1, .5), (2, .35), (3, .15), (4, .08)))
    save("hum", hum, .5)

    creak = synth(.6, lambda t: 95 + 45 * math.sin(TAU * 3 * t), adsr(.6, .05, .2),
                  [(h, 1 / h) for h in range(1, 12)], vib=.03, vibf=23)
    save("creak", creak, .35)

    save("bubble", synth(.07, lambda t: 420 + 3200 * t, expdec(38)), .45)
    save("tap", synth(.06, 880, expdec(60), ((1, 1), (2, .3))), .35)

    # error amable: dos notas graves que bajan ("uh-oh")
    save("error", synth(.16, 392, adsr(.16, .01, .05), ((1, 1), (2, .4), (3, .2))) +
         synth(.26, lambda t: 330 - 40 * t, adsr(.26, .01, .1), ((1, 1), (2, .4), (3, .2))), .5)

    # apagón: "piuuu" descendente
    save("apagon", synth(1.1, lambda t: 900 * math.exp(-2.6 * t) + 60, adsr(1.1, .01, .4),
                         ((1, 1), (2, .3), (3, .15)), vib=.02, vibf=9), .55)

    # suspiro de Blub: burbujitas lentas que bajan
    sigh = [0.0] * int(1.0 * SR)
    for i in range(5):
        sigh = mix_at(sigh, synth(.12, lambda t, b=700 - i * 80: b - 600 * t, expdec(18)), .12 + i * .16, 1 - i * .12)
    save("suspiro", sigh, .4)

    # puerta: golpe metálico grave + siseo
    door = synth(.5, lambda t: 110 - 40 * t, expdec(7), ((1, 1), (2.7, .5), (5.1, .25)))
    door = mix_at(door, [x * math.exp(-10 * i / SR) for i, x in enumerate(lowpass(noise(.4), .2))], 0, .5)
    save("puerta", door, .6)

    # revelación: arpegio mágico
    magic = [0.0] * int(1.6 * SR)
    for i, f in enumerate([784, 988, 1175, 1568, 1976, 2349]):
        magic = mix_at(magic, synth(.9, f, expdec(4), ((1, 1), (2, .2))), i * .11, .6)
    save("magia", magic, .5)

    # cancioncilla de la radio (bucle de 8 compases a 120 ppm, 16 s)
    beat = .5
    melody = [523, 659, 784, 659, 698, 880, 784, 0, 587, 698, 880, 698, 659, 784, 523, 0,
              523, 659, 784, 1047, 988, 784, 880, 0, 784, 698, 659, 587, 523, 587, 523, 0]
    bass = [131, 196, 147, 196, 175, 220, 196, 165]
    song = [0.0] * int(len(melody) * beat * SR)
    for i, f in enumerate(melody):
        if f:
            song = mix_at(song, synth(beat * .9, f, adsr(beat * .9, .01, .12), ((1, 1), (2, .35), (3, .1))), i * beat, .5)
    for i, f in enumerate(bass):
        for k in range(4):
            song = mix_at(song, synth(beat * .6, f, expdec(6), ((1, 1), (2, .5))), (i * 4 + k) * beat, .45)
    for i in range(len(melody) * 2):
        tick = [x * math.exp(-60 * j / SR) for j, x in enumerate(noise(.05))]
        song = mix_at(song, tick, i * beat / 2, .12 if i % 2 else .25)
    save("radio", song[: int(len(melody) * beat * SR)], .6)

    print("Sonidos generados en", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
