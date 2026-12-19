"""Short 2026-12-19 15:00 — Mente y emociones: ¿Tratás de no pensar en algo? (oso blanco, Wegner 1987).

Fuente: Wegner, Schneider, Carter y White, "Paradoxical effects of thought suppression",
Journal of Personality and Social Psychology 53(1), 1987 (resumen PubMed; APA Monitor oct. 2011).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Wegner y col., J. Pers. Soc. Psychol., 1987"
BEAR = (236, 236, 228)


def bear(d, cx, cy, s, col=BEAR, ink=K):
    """Cabeza de oso polar con primitivas."""
    circle(d, cx - s * 0.36, cy - s * 0.34, s * 0.17, fill=col)
    circle(d, cx + s * 0.36, cy - s * 0.34, s * 0.17, fill=col)
    circle(d, cx - s * 0.36, cy - s * 0.34, s * 0.08, fill=(200, 200, 192))
    circle(d, cx + s * 0.36, cy - s * 0.34, s * 0.08, fill=(200, 200, 192))
    circle(d, cx, cy, s * 0.5, fill=col)
    d.ellipse([S(cx - s * 0.22), S(cy + s * 0.02), S(cx + s * 0.22), S(cy + s * 0.32)], fill=(214, 214, 206))
    circle(d, cx - s * 0.18, cy - s * 0.1, s * 0.05, fill=ink)
    circle(d, cx + s * 0.18, cy - s * 0.1, s * 0.05, fill=ink)
    d.ellipse([S(cx - s * 0.08), S(cy + s * 0.06), S(cx + s * 0.08), S(cy + s * 0.15)], fill=ink)


def car(d, cx, cy, s, col=R):
    """Auto genérico (sin marca)."""
    rrect(d, cx - s * 0.5, cy - s * 0.08, cx + s * 0.5, cy + s * 0.16, s * 0.07, fill=col)
    d.polygon([(S(cx - s * 0.3), S(cy - s * 0.07)), (S(cx - s * 0.18), S(cy - s * 0.27)),
               (S(cx + s * 0.18), S(cy - s * 0.27)), (S(cx + s * 0.32), S(cy - s * 0.07))], fill=col)
    d.polygon([(S(cx - s * 0.22), S(cy - s * 0.09)), (S(cx - s * 0.14), S(cy - s * 0.22)),
               (S(cx - s * 0.02), S(cy - s * 0.22)), (S(cx - s * 0.02), S(cy - s * 0.09))], fill=(150, 200, 255))
    d.polygon([(S(cx + s * 0.03), S(cy - s * 0.09)), (S(cx + s * 0.03), S(cy - s * 0.22)),
               (S(cx + s * 0.15), S(cy - s * 0.22)), (S(cx + s * 0.24), S(cy - s * 0.09))], fill=(150, 200, 255))
    for x in (-0.28, 0.28):
        circle(d, cx + s * x, cy + s * 0.17, s * 0.1, fill=K2 if 'K2' in globals() else (40, 40, 40), outline=C, width=6)
    circle(d, cx + s * 0.45, cy, s * 0.03, fill=Y)


def b1(d, t):
    pop_line(d, t, 0.0, 540, 330, "NO PIENSES EN", 140, C)
    pop_line(d, t, 0.2, 540, 490, "UN OSO BLANCO", 150, Y)
    e = back(prog(t, 0.6, 0.45))
    if e > 0.02:
        bob = math.sin(t * 3) * 10
        bear(d, 540, 900 + bob, 440 * e)
    if t > 1.6:
        ban(d, 540, 900, 300, ease_out(prog(t, 1.6, 0.35)), width=30)
    sx, sy = shake(t, 2.5, 0.35, 14)
    pop_line(d, t, 2.4, 540 + sx, 1340 + sy, "¿YA LO PENSASTE?", 125, C)
    slide_line(d, t, 2.9, 540, 1480, "tranqui, a todos nos pasa", 48, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "UN EXPERIMENTO", 130, C)
    slide_line(d, lt, 0.3, 540, 430, "DE 1987", 130, Y)
    slide_line(d, lt, 0.7, 540, 560, "les pidieron NO pensar en un oso blanco", 44, C, kind="SemiBold", dy=25)
    # temporizador de 5 minutos
    e = back(prog(lt, 0.9, 0.4))
    if e > 0.02:
        pr = ease_in_out(prog(lt, 1.2, 2.2))
        clock(d, 540, 870, 200 * e, pr, turns=1, fill_deg=360)
    pop_line(d, lt, 1.4, 540, 1180, "5 MINUTOS", 170, Y)
    slide_line(d, lt, 1.9, 540, 1310, "diciendo en voz alta todo lo que pensaban", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1420, FUENTE, 34, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "Y TOCAR UNA", 120, C)
    pop_line(d, lt, 0.3, 540, 440, "CAMPANITA", 160, Y)
    slide_line(d, lt, 0.6, 540, 560, "cada vez que se les cruzaba el oso", 46, C, kind="SemiBold", dy=25)
    rings = [1.0, 1.5, 1.95, 2.35]
    last = max([r for r in rings if lt >= r], default=None)
    ang = 0.0
    if last is not None:
        k = lt - last
        ang = math.sin(k * 30) * 18 * max(0, 1 - k * 2.5)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        cx, cy = 540 + ang * 3, 830
        bell(d, cx, cy, 330 * e, Y)
        if last is not None and lt - last < 0.35:
            a = 1 - (lt - last) / 0.35
            for side in (-1, 1):
                for j in range(2):
                    r = 200 + j * 45
                    a0, a1 = (-30, 30) if side == 1 else (150, 210)
                    d.arc([S(540 - r), S(cy - r), S(540 + r), S(cy + r)], a0, a1, fill=mix(K, C, a * (1 - j * 0.4)), width=S(10))
    stamp(d, lt, 2.6, 540, 1200, 450, 95, "MÁS DE 1 VEZ", fill=R, ink=C, size=120)
    slide_line(d, lt, 2.9, 540, 1360, "por minuto, en promedio", 50, C, kind="SemiBold", dy=25)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 300, "Y DESPUÉS,", 120, C)
    slide_line(d, lt, 0.3, 540, 420, "cuando los dejaron pensar en el oso...", 44, C, kind="SemiBold", dy=25)
    # pelota que se aplasta y rebota alto
    floor = 1060
    pr = prog(lt, 0.6, 2.0)
    if pr > 0:
        d.line([S(240), S(floor), S(840), S(floor)], fill=G, width=S(8))
        if pr < 0.3:
            q = pr / 0.3
            y = lerp(560, floor - 80, q * q); sq = 1.0
        elif pr < 0.42:
            q = (pr - 0.3) / 0.12
            y = floor - 80 + 30 * math.sin(q * math.pi); sq = 1 - 0.4 * math.sin(q * math.pi)
        else:
            q = (pr - 0.42) / 0.58
            y = floor - 80 - 420 * (1 - (1 - q) ** 2); sq = 1.0
        rx, ry = 80 / sq ** 0.5, 80 * sq
        d.ellipse([S(540 - rx), S(y - ry), S(540 + rx), S(y + ry)], fill=BEAR)
        circle(d, 540 - rx * 0.3, y - ry * 0.2, 9, fill=K)
        circle(d, 540 + rx * 0.3, y - ry * 0.2, 9, fill=K)
    sx, sy = shake(lt, 2.0, 0.35, 16)
    pop_line(d, lt, 1.9, 540 + sx, 1200 + sy, "REBOTÓ", 190, R, dur=0.28)
    slide_line(d, lt, 2.3, 540, 1340, "lo pensaron MÁS que los que", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.45, 540, 1400, "nunca habían intentado frenarlo", 46, C, kind="SemiBold", dy=25)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 300, "LO QUE SÍ AYUDÓ:", 120, C)
    pop_line(d, lt, 0.4, 540, 450, "OTRA COSA", 160, Y)
    pop_line(d, lt, 0.6, 540, 590, "CONCRETA", 130, Y)
    # el oso se va y entra el auto
    p = ease_in_out(prog(lt, 1.0, 0.8))
    if lt > 0.3:
        bear(d, lerp(540, -300, p), 880, 300)
        car(d, lerp(1400, 540, p), 900, 420)
    slide_line(d, lt, 1.9, 540, 1150, "como imaginar un auto rojo", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.1, 540, 1215, "después, el oso volvía menos", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1310, FUENTE, 34, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "NO PELEES CON", 120, C)
    slide_line(d, lt, 0.25, 540, 460, "EL PENSAMIENTO", 130, Y)
    slide_line(d, lt, 0.5, 540, 570, "cambiá el foco a algo concreto", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.7, 0.4))
    if e > 0.02:
        bear(d, 540, 820, 230 * e)
    pop_line(d, lt, 1.2, 540, 1060, "¿PENSASTE EN EL OSO?", 105, C)
    pill(d, lt, 1.6, 540, 1200, 860, "SÍ O NO, EN LOS COMENTARIOS", fill=Y, ink=K, size=40, h=100)
    slide_line(d, lt, 2.0, 540, 1330, "si algo te da vueltas por semanas,", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.1, 540, 1385, "hablalo con alguien de confianza", 40, C, kind="SemiBold", dy=20)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.2, "pop", 0.3); ev(0.6, "shimmer"); ev(1.6, "swipe"); ev(1.85, "thump")
ev(2.4, "stamp"); ev(2.9, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3); ev(4.7, "tap"); ev(4.9, "pop")
for k in range(14): ev(5.2 + k * 0.15, "tick", 0.3 if k % 2 else -0.3)
ev(5.4, "thump"); ev(5.9, "tap"); ev(6.4, "tap", 0.2)
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.5, "pop", 0.2); ev(8.6, "tap")
for r in (1.0, 1.5, 1.95, 2.35): ev(8 + r, "ding", 0.25 if r in (1.5, 2.35) else -0.25)
ev(10.45, "whoosh"); ev(10.6, "stamp"); ev(10.9, "tap")
ev(12.1, "tap"); ev(12.3, "tap", 0.3); ev(12.6, "whoosh", -0.2); ev(13.2, "thump"); ev(13.9, "stamp"); ev(14.3, "tap"); ev(14.45, "tap", 0.2)
ev(16.1, "tap"); ev(16.4, "pop", -0.2); ev(16.6, "pop", 0.2); ev(17.0, "swipe", -0.5); ev(17.3, "whoosh", 0.5)
ev(17.9, "tap"); ev(18.1, "tap", 0.2); ev(18.4, "tap", -0.2)
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.5, "tap"); ev(20.7, "pop"); ev(21.2, "thump"); ev(21.6, "click"); ev(22.0, "tap"); ev(22.1, "tap", 0.2)

if __name__ == "__main__":
    main(BEATS_EP)
