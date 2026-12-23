"""Short 2026-12-23 20:00 — Mente y emociones: ¿un recuerdo te puede abrigar? La nostalgia da calor.

Fuente: Zhou, Wildschut, Sedikides, Chen y Vingerhoets, "Heartwarming memories: Nostalgia maintains physiological
comfort", Emotion 12(4), 2012 (PubMed 22390713; comunicado Univ. de Southampton / EurekAlert dic. 2012;
BPS Research Digest "Feeling chilly? Indulge in some nostalgia"):
1) diario de 30 días (19 personas): más nostalgia en los días más fríos.
2) 90 universitarios en salas a 20 °C, 24 °C o 28 °C: más nostalgia en la fría (24 y 28 no difirieron).
3) en una sala fría, quienes recordaron algo nostálgico estimaron la sala más cálida.
4) 64 universitarios: tras un recuerdo nostálgico aguantaron más tiempo la mano en agua helada (sin cifra de segundos).
Wildschut: la nostalgia cumple una función homeostática y "puede combatir la soledad".
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Zhou, Wildschut, Sedikides y otros, Emotion, 2012"
ICE = (140, 200, 255)
ORANGE = (255, 140, 40)


def flake(d, cx, cy, s, col=ICE, rot=0.0):
    if s < 3: return
    for k in range(3):
        a = rot + k * math.pi / 3
        dx, dy = math.cos(a) * s, math.sin(a) * s
        d.line([S(cx - dx), S(cy - dy), S(cx + dx), S(cy + dy)], fill=col, width=int(max(1, S(s * 0.16))))
        for sgn in (-1, 1):
            bx, by = cx + sgn * dx * 0.55, cy + sgn * dy * 0.55
            for b in (-0.6, 0.6):
                aa = a + b + (0 if sgn > 0 else math.pi)
                d.line([S(bx), S(by), S(bx + math.cos(aa) * s * 0.35), S(by + math.sin(aa) * s * 0.35)], fill=col, width=int(max(1, S(s * 0.12))))


def snow(d, t, alpha=1.0):
    rnd = random.Random(3)
    for k in range(26):
        x = rnd.uniform(30, 1050) + math.sin(t * 1.3 + k) * 25
        y = -60 + ((t * rnd.uniform(60, 140) + rnd.uniform(0, 2000)) % 2040)
        flake(d, x, y, rnd.uniform(10, 24), mix(K, ICE, 0.45 * alpha), t * 0.5 + k)


def thermo(d, cx, cy, h, lvl, col):
    """Termómetro vertical; lvl 0..1."""
    w = h * 0.16
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2 - w * 0.4, w / 2, fill=(45, 45, 45), outline=C, width=6)
    circle(d, cx, cy + h / 2, w * 0.95, fill=col, outline=C, width=6)
    top = cy + h / 2 - (h - w * 0.6) * lvl
    rrect(d, cx - w * 0.22, top, cx + w * 0.22, cy + h / 2, w * 0.22, fill=col)
    for k in range(5):
        y = cy - h / 2 + w * 0.8 + k * (h - w * 1.6) / 4
        d.line([S(cx + w / 2 + 8), S(y), S(cx + w / 2 + 34), S(y)], fill=G, width=S(5))


def photo(d, cx, cy, s, rot):
    """Foto vieja tipo polaroid con un arbolito y dos personitas (dibujo propio)."""
    ca, sa = math.cos(rot), math.sin(rot)
    P = lambda pts: [(S(cx + (x * ca - y * sa) * s), S(cy + (x * sa + y * ca) * s)) for x, y in pts]
    d.polygon(P([(-.5, -.55), (.5, -.55), (.5, .62), (-.5, .62)]), fill=(240, 232, 210))
    d.polygon(P([(-.42, -.47), (.42, -.47), (.42, .35), (-.42, .35)]), fill=(120, 70, 30))
    d.polygon(P([(-.2, .25), (0, -.35), (.2, .25)]), fill=GREEN)
    d.polygon(P([(-.03, .25), (.03, .25), (.03, .33), (-.03, .33)]), fill=(90, 50, 20))
    for px in (-.3, .3):
        hx, hy = cx + (px * ca - .04 * sa) * s, cy + (px * sa + .04 * ca) * s
        circle(d, hx, hy, s * .05, fill=Y)
        d.polygon(P([(px - .08, .33), (px, .1), (px + .08, .33)]), fill=Y)
    for (lx, ly) in [(-.1, -.1), (.08, 0), (-.05, .12), (.1, .18)]:
        d.polygon(P([(lx - .02, ly - .02), (lx + .02, ly - .02), (lx + .02, ly + .02), (lx - .02, ly + .02)]), fill=R)


def b1(d, t):
    snow(d, t)
    pop_line(d, t, -0.25, 540, 560, "¿UN RECUERDO", 160, C)
    pop_line(d, t, 0.15, 540, 740, "TE PUEDE", 160, C)
    pop_line(d, t, 0.5, 540, 940, "ABRIGAR?", 220, Y)
    e = back(prog(t, 1.0, 0.4))
    if e > 0.02:
        lvl = 0.15 + 0.65 * ease_in_out(prog(t, 1.4, 1.8))
        thermo(d, 540, 1360, 380 * e, lvl, mix(ICE, ORANGE, lvl))
    slide_line(d, t, 1.8, 540, 1680, "un estudio dice que sí", 48, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "ANOTARON SU NOSTALGIA", 92, C)
    slide_line(d, lt, 0.3, 540, 400, "DURANTE 30 DÍAS", 120, Y)
    # calendario 6x5
    x0, y0, cw = 210, 520, 110
    n = int(30 * ease_out(prog(lt, 0.5, 1.5)))
    for i in range(30):
        cx = x0 + (i % 6) * cw + 50
        cy = y0 + (i // 6) * cw + 50
        cold = i in (3, 8, 14, 15, 21, 26)
        if i < n:
            rrect(d, cx - 45, cy - 45, cx + 45, cy + 45, 14, fill=(30, 60, 100) if cold else K2)
            if cold: flake(d, cx, cy, 26, ICE, lt)
            else: text_c(d, cx, cy, str(i + 1), "Bold", 34, G)
        else:
            rrect(d, cx - 45, cy - 45, cx + 45, cy + 45, 14, outline=(50, 50, 50), width=3)
    pop_line(d, lt, 2.1, 540, 1190, "LOS DÍAS MÁS FRÍOS:", 100, C)
    pop_line(d, lt, 2.35, 540, 1320, "MÁS NOSTALGIA", 140, ICE)
    slide_line(d, lt, 2.7, 540, 1450, FUENTE, 34, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "90 ESTUDIANTES", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "en salas a distinta temperatura", 46, C, kind="SemiBold", dy=25)
    rooms = [(260, "20°", ICE, 0.25), (540, "24°", Y, 0.5), (820, "28°", ORANGE, 0.8)]
    for k, (cx, lab, col, lvl) in enumerate(rooms):
        e = back(prog(lt, 0.5 + k * 0.2, 0.35))
        if e < 0.02: continue
        hi = k == 0 and lt > 1.9
        rrect(d, cx - 120 * e, 560, cx + 120 * e, 1000, 30, fill=(30, 60, 100) if hi else K2, outline=ICE if hi else (70, 70, 70), width=8)
        thermo(d, cx, 740, 220 * e, lvl, col)
        text_c(d, cx, 930, lab, "A", 80, col, scale=e)
    if lt > 1.9:
        flake(d, 260, 560, 40, ICE, lt * 2)
    pop_line(d, lt, 1.9, 540, 1150, "EN LA FRÍA", 130, ICE)
    pop_line(d, lt, 2.15, 540, 1290, "MÁS NOSTALGIA", 130, C)
    slide_line(d, lt, 2.5, 540, 1410, "el frío nos lleva a buscar recuerdos lindos", 42, C, kind="SemiBold", dy=25)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "Y AL RECORDAR", 130, C)
    slide_line(d, lt, 0.3, 540, 430, "ALGO LINDO...", 130, Y)
    e = back(prog(lt, 0.4, 0.45))
    if e > 0.02:
        photo(d, 400, 800, 360 * e, -0.08)
    lvl = 0.2 + 0.6 * ease_in_out(prog(lt, 1.2, 1.4))
    if e > 0.02:
        thermo(d, 790, 800, 400 * e, lvl, mix(ICE, ORANGE, lvl))
    pop_line(d, lt, 2.1, 540, 1150, "LA SALA FRÍA", 120, C)
    pop_line(d, lt, 2.35, 540, 1290, "LES PARECIÓ MÁS CÁLIDA", 100, ORANGE)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "AGUANTARON LA MANO", 105, C)
    slide_line(d, lt, 0.3, 540, 410, "EN AGUA HELADA", 125, ICE)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        # balde
        d.polygon([(S(540 - 240 * e), S(620)), (S(540 + 240 * e), S(620)), (S(540 + 190 * e), S(1020)), (S(540 - 190 * e), S(1020))], fill=(60, 90, 130))
        d.rectangle([S(540 - 235 * e), S(660), S(540 + 235 * e), S(700)], fill=(90, 160, 230))
        rnd = random.Random(8)
        for k in range(5):
            bx = 540 + rnd.uniform(-170, 170) * e; by = 680 + math.sin(lt * 3 + k) * 6
            rrect(d, bx - 34 * e, by - 30, bx + 34 * e, by + 30, 10, fill=(215, 240, 255))
        # mano (antebrazo) que entra
        dip = ease_in_out(prog(lt, 0.8, 0.6))
        hy = lerp(470, 760, dip)
        rrect(d, 600, hy - 260, 700, hy + 60, 46, fill=(230, 180, 140))
        d.rectangle([S(540 - 235 * e), S(700), S(540 + 235 * e), S(1018)], fill=(60, 90, 130))
        for k in range(4):
            bx = 450 + k * 70 * e
            rrect(d, bx - 26, 760 + (k % 2) * 90, bx + 26, 812 + (k % 2) * 90, 8, fill=(170, 215, 250))
    stamp(d, lt, 2.0, 540, 1170, 330, 100, "MÁS TIEMPO", fill=ICE, ink=K, size=130)
    slide_line(d, lt, 2.5, 540, 1330, "si antes pensaban en un recuerdo nostálgico", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1410, "64 estudiantes · " + FUENTE, 32, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    snow(d, lt, 0.6)
    slide_line(d, lt, 0.1, 540, 330, "LA NOSTALGIA", 140, C)
    slide_line(d, lt, 0.3, 540, 480, "ABRIGA", 170, ORANGE)
    slide_line(d, lt, 0.6, 540, 610, "y hasta puede ayudar contra la soledad", 42, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.7, 0.4))
    if e > 0.02: heart(d, 540, 790, 170 * e, R)
    pop_line(d, lt, 1.2, 540, 1010, "¿QUÉ RECUERDO", 125, C)
    pop_line(d, lt, 1.4, 540, 1150, "DE NAVIDAD", 140, Y)
    pop_line(d, lt, 1.6, 540, 1290, "TE VUELVE?", 125, C)
    pill(d, lt, 2.1, 540, 1460, 620, "CONTALO ABAJO", fill=R, ink=C, size=44, h=100)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.05, "pop", -0.3); ev(0.15, "pop", 0.3); ev(0.5, "thump")
ev(1.0, "pop"); ev(1.5, "whoosh"); ev(1.85, "tap")
ev(4.1, "tap", -0.2); ev(4.3, "tap", 0.2)
for k in range(15): ev(4.5 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(6.1, "pop"); ev(6.35, "thump"); ev(6.7, "click")
ev(8.1, "tap"); ev(8.3, "tap")
for k in range(3): ev(8.5 + k * 0.2, "pop", -0.4 + k * 0.4)
ev(9.9, "shimmer"); ev(9.95, "thump"); ev(10.15, "pop"); ev(10.5, "tap")
ev(12.1, "tap"); ev(12.3, "tap"); ev(12.4, "rustle"); ev(12.5, "pop")
for k in range(10): ev(13.2 + k * 0.13, "tick", 0.3)
ev(14.1, "pop"); ev(14.35, "thump")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.5, "rustle")
ev(16.9, "whoosh"); ev(17.4, "swipe")
for k in range(5): ev(17.5 + k * 0.08, "click", -0.3 + k * 0.15)
ev(17.95, "stamp"); ev(18.5, "tap"); ev(18.7, "tap")
ev(20.1, "tap"); ev(20.3, "thump"); ev(20.6, "tap"); ev(20.75, "pop")
ev(21.2, "pop", -0.2); ev(21.4, "pop", 0.2); ev(21.6, "pop"); ev(22.1, "whoosh"); ev(22.2, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
