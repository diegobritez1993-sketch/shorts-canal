"""Short 2026-12-23 15:00 — Curiosidades y hábitos: ¿el azúcar pone loco a tu hijo? El mito y la trampa de las mamás.

Fuentes:
1) Wolraich, Wilson y White, "The effect of sugar on behavior or cognition in children. A meta-analysis",
   JAMA 274(20):1617-21, 1995 (PubMed 7474248): 16 informes con 23 estudios (doble ciego); el azúcar no afectó
   la conducta ni el rendimiento cognitivo de los chicos (no se descarta un efecto chico o en algunos chicos).
2) Hoover y Milich, "Effects of sugar ingestion expectancies on mother-child interactions",
   J. of Abnormal Child Psychology, 1994 (UKnowledge, Univ. de Kentucky): 35 varones de 5 a 7 años que sus madres
   consideraban "sensibles al azúcar"; TODOS tomaron un endulzante sin azúcar (aspartamo); a la mitad de las mamás les dijeron
   que su hijo había tomado mucha azúcar: esas mamás lo calificaron como más hiperactivo y se quedaban más pegadas a él
   (además, tendencia a criticarlo más).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

PINK = (255, 105, 160)
BLUE = (70, 140, 240)


def candy(d, cx, cy, s, rot, col):
    """Caramelo envuelto: centro redondo + dos alitas de papel."""
    if s < 4: return
    ca, sa = math.cos(rot), math.sin(rot)
    for side in (-1, 1):
        pts = [(side * .3, 0), (side * .75, -.32), (side * .75, .32)]
        d.polygon([(S(cx + (x * ca - y * sa) * s), S(cy + (x * sa + y * ca) * s)) for x, y in pts], fill=mix(col, C, .35))
    circle(d, cx, cy, s * .36, fill=col)
    d.arc([S(cx - s * .22), S(cy - s * .22), S(cx + s * .22), S(cy + s * .22)], 200, 330, fill=C, width=int(max(1, S(s * .06))))


def gauge(d, cx, cy, r, val):
    """Medidor semicircular; val 0..1 (0 = nada)."""
    d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], 180, 360, fill=(60, 60, 60), width=S(40))
    for k in range(11):
        a = math.pi + k / 10 * math.pi
        d.line([S(cx + math.cos(a) * (r - 60)), S(cy + math.sin(a) * (r - 60)), S(cx + math.cos(a) * (r - 85)), S(cy + math.sin(a) * (r - 85))], fill=G, width=S(6))
    a = math.pi + val * math.pi
    d.line([S(cx), S(cy), S(cx + math.cos(a) * r * 0.82), S(cy + math.sin(a) * r * 0.82)], fill=Y, width=S(16))
    circle(d, cx, cy, 28, fill=Y)
    text_c(d, cx - r + 10, cy + 55, "NADA", "Black", 34, C)
    text_c(d, cx + r - 10, cy + 55, "MUCHO", "Black", 34, G)


def glass(d, cx, cy, w, h, fill_p, col=(255, 150, 60)):
    d.polygon([(S(cx - w / 2), S(cy - h / 2)), (S(cx + w / 2), S(cy - h / 2)), (S(cx + w * .38), S(cy + h / 2)), (S(cx - w * .38), S(cy + h / 2))], fill=(40, 40, 40))
    if fill_p > 0:
        top = cy + h / 2 - h * 0.85 * fill_p
        q = (top - (cy - h / 2)) / h
        wt = w / 2 - (w / 2 - w * .38) * q
        d.polygon([(S(cx - wt), S(top)), (S(cx + wt), S(top)), (S(cx + w * .38), S(cy + h / 2)), (S(cx - w * .38), S(cy + h / 2))], fill=col)
    d.line([S(cx - w / 2), S(cy - h / 2), S(cx - w * .38), S(cy + h / 2), S(cx + w * .38), S(cy + h / 2), S(cx + w / 2), S(cy - h / 2)], fill=C, width=S(10), joint="curve")


def eye(d, cx, cy, w, look, open_=1.0):
    h = w * 0.55 * open_
    if h < 3:
        d.line([S(cx - w / 2), S(cy), S(cx + w / 2), S(cy)], fill=C, width=S(10)); return
    d.ellipse([S(cx - w / 2), S(cy - h / 2), S(cx + w / 2), S(cy + h / 2)], fill=C)
    px = cx + look * w * 0.22
    circle(d, px, cy, min(h / 2 - 4, w * 0.2), fill=BLUE)
    circle(d, px, cy, min(h / 2 - 4, w * 0.2) * 0.5, fill=K)


def b1(d, t):
    rnd = random.Random(5)
    for k in range(14):
        x = rnd.uniform(80, 1000); sp = rnd.uniform(220, 420); ph = rnd.uniform(0, 1)
        y = -120 + ((t * sp + ph * 2200) % 2200)
        col = [PINK, Y, BLUE, R, GREEN][k % 5]
        col = mix(K, col, 0.22 + 0.78 * clamp((abs(y - 1010) - 360) / 140))   # detrás del titular, apagados
        candy(d, x, y, rnd.uniform(50, 85), t * rnd.uniform(-2, 2) + k, col)
    pop_line(d, t, -0.25, 540, 760, "¿EL AZÚCAR", 170, C)
    pop_line(d, t, 0.15, 540, 950, "PONE LOCO", 190, Y)
    pop_line(d, t, 0.5, 540, 1135, "A TU HIJO?", 170, C)
    pill(d, t, 1.6, 540, 1330, 760, "LA CIENCIA DICE OTRA COSA", fill=R, ink=C, size=44, h=100)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "LO REVISARON EN", 110, C)
    n = int(round(23 * ease_out(prog(lt, 0.5, 1.4))))
    if lt > 0.5:
        pop_line(d, lt, 0.5, 540, 520, str(n), 330, Y)
    pop_line(d, lt, 0.7, 540, 730, "EXPERIMENTOS", 130, C)
    # papeles que se apilan
    for k in range(6):
        p = back(prog(lt, 0.8 + k * 0.18, 0.3))
        if p <= 0.02: continue
        y = 1080 - k * 26
        x = 540 + (k % 2 * 2 - 1) * 14
        rrect(d, x - 210 * p, y - 70, x + 210 * p, y + 70, 16, fill=C if k % 2 == 0 else (225, 220, 210))
        for j in range(3):
            d.line([S(x - 150 * p), S(y - 30 + j * 26), S(x + (150 - j * 40) * p), S(y - 30 + j * 26)], fill=G, width=S(8))
    slide_line(d, lt, 2.2, 540, 1250, "con chicos, en doble ciego:", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1315, "nadie sabía quién tomó azúcar", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1420, "Wolraich y otros, JAMA, 1995", 36, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "¿Y CUÁNTO LOS", 120, C)
    slide_line(d, lt, 0.3, 540, 430, "ALTERÓ?", 140, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        wob = 0.55 * (1 - ease_out(prog(lt, 0.8, 1.2))) * (0.6 + 0.4 * math.sin(lt * 14))
        gauge(d, 540, 900, 330 * e, max(0.0, wob))
    stamp(d, lt, 2.0, 540, 1150, 330, 105, "CASI NADA", fill=Y, size=140)
    slide_line(d, lt, 2.5, 540, 1330, "ni en la conducta", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.65, 540, 1395, "ni en cómo rendían", 48, C, kind="SemiBold", dy=25)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "Y LA TRAMPA:", 130, Y)
    slide_line(d, lt, 0.3, 540, 400, "35 nenes de 5 a 7 años", 48, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        glass(d, 540, 760, 260 * e, 340 * e, ease_in_out(prog(lt, 0.7, 1.0)))
    # etiqueta: primero "AZÚCAR", después se tacha
    if lt > 0.9:
        pop_line(d, lt, 0.9, 540, 1035, "A LAS MAMÁS LES DIJERON:", 64, C)
        pop_line(d, lt, 1.2, 540, 1160, "\"TOMÓ AZÚCAR\"", 120, PINK)
    p = prog(lt, 2.0, 0.3)
    if p > 0:
        d.line([S(260), S(1175), S(lerp(260, 820, ease_out(p))), S(1145)], fill=R, width=S(16))
    pill(d, lt, 2.3, 540, 1320, 820, "PERO ERA ENDULZANTE SIN AZÚCAR", fill=C, ink=K, size=40, h=96)
    slide_line(d, lt, 2.6, 540, 1440, "Hoover y Milich, Univ. de Kentucky, 1994", 34, G, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 300, "IGUAL LOS VIERON", 120, C)
    pop_line(d, lt, 0.35, 540, 450, "MÁS HIPERACTIVOS", 140, R)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        blink = 1.0 if (lt % 1.4) > 0.12 else 0.1
        look = math.sin(lt * 3.2)
        eye(d, 360, 790, 280 * e, look, blink)
        eye(d, 720, 790, 280 * e, look, blink)
    slide_line(d, lt, 1.4, 540, 1010, "y se les quedaban más encima,", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.55, 540, 1075, "vigilándolos", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.2, 540, 1240, "EL CAMBIO ESTABA", 100, C)
    pop_line(d, lt, 2.45, 540, 1370, "EN LA MIRADA", 130, Y)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "NO ES EL AZÚCAR:", 120, C)
    slide_line(d, lt, 0.3, 540, 480, "ES LO QUE ESPERÁS", 125, Y)
    for k, col in enumerate([PINK, Y, BLUE]):
        p = back(prog(lt, 0.6 + k * 0.12, 0.3))
        candy(d, 340 + k * 200, 690, 90 * p, math.sin(lt * 2 + k) * 0.4, col)
    slide_line(d, lt, 0.9, 540, 830, "(igual, el azúcar con medida: por los dientes)", 36, G, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.3, 540, 1020, "¿VOS TAMBIÉN", 130, C)
    pop_line(d, lt, 1.5, 540, 1170, "LO CREÍAS?", 150, Y)
    pill(d, lt, 2.0, 540, 1350, 640, "SÍ O NO EN COMENTARIOS", fill=R, ink=C, size=42, h=96)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.05, "pop", -0.3); ev(0.15, "pop", 0.3); ev(0.5, "pop", -0.2)
for k in range(5): ev(0.8 + k * 0.15, "rustle", 0.4 if k % 2 else -0.4)
ev(1.6, "whoosh"); ev(1.75, "tap")
ev(4.1, "tap")
for k in range(14): ev(4.5 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(4.7, "pop")
for k in range(6): ev(4.8 + k * 0.18, "rustle", 0.3 if k % 2 else -0.3)
ev(6.2, "tap", -0.2); ev(6.4, "tap", 0.2); ev(6.6, "click")
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.5, "whoosh")
for k in range(8): ev(8.8 + k * 0.15, "tick", 0.2 if k % 2 else -0.2)
ev(9.95, "stamp"); ev(10.5, "tap", -0.2); ev(10.65, "tap", 0.2)
ev(12.1, "pop"); ev(12.3, "tap"); ev(12.7, "rustle")
ev(12.9, "pop", -0.2); ev(13.2, "pop", 0.2); ev(14.0, "swipe"); ev(14.1, "thump"); ev(14.3, "whoosh"); ev(14.6, "click")
ev(16.1, "tap"); ev(16.35, "thump"); ev(16.5, "pop")
for k in range(3): ev(16.5 + 0.12 + k * 1.4, "click", 0.3)
ev(17.4, "tap", -0.2); ev(17.55, "tap", 0.2); ev(18.2, "pop"); ev(18.45, "stamp")
ev(20.1, "tap"); ev(20.3, "thump")
for k in range(3): ev(20.6 + k * 0.12, "pop", -0.4 + k * 0.4)
ev(20.9, "tap"); ev(21.3, "pop"); ev(21.5, "pop"); ev(22.0, "whoosh"); ev(22.1, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
