"""Short 2026-12-27 15:00 — Curiosidades y hábitos.
Agrupar tentaciones (temptation bundling): la novela que te atrapa, solo en el gym.
Fuente: Milkman, Minson y Volpp, Management Science 2014 (Knowledge at Wharton, 2014; PubMed 25843979).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Milkman, Minson y Volpp, Management Science 2014"

def dumbbell(d, cx, cy, s, col, rot=0.0):
    """Mancuerna dibujada con primitivas (rot en radianes)."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(x, y): return (S(cx + x * ca - y * sa), S(cy + x * sa + y * ca))
    def box(x0, y0, x1, y1):
        d.polygon([P(x0, y0), P(x1, y0), P(x1, y1), P(x0, y1)], fill=col)
    box(-s * 0.36, -s * 0.05, s * 0.36, s * 0.05)
    for side in (-1, 1):
        box(side * s * 0.30 - s * 0.045, -s * 0.22, side * s * 0.30 + s * 0.045, s * 0.22)
        box(side * s * 0.41 - s * 0.045, -s * 0.30, side * s * 0.41 + s * 0.045, s * 0.30)

def headphones(d, cx, cy, s, col):
    w = int(S(s * 0.09))
    d.arc([S(cx - s * 0.42), S(cy - s * 0.45), S(cx + s * 0.42), S(cy + s * 0.4)], 180, 360, fill=col, width=w)
    d.line([S(cx - s * 0.42), S(cy - s * 0.03), S(cx - s * 0.42), S(cy + s * 0.12)], fill=col, width=w)
    d.line([S(cx + s * 0.42), S(cy - s * 0.03), S(cx + s * 0.42), S(cy + s * 0.12)], fill=col, width=w)
    for side in (-1, 1):
        rrect(d, cx + side * s * 0.42 - s * 0.11, cy - s * 0.02, cx + side * s * 0.42 + s * 0.11, cy + s * 0.34, s * 0.07, fill=col)

def lock(d, cx, cy, s, col, ink=K, open_=0.0):
    up = s * 0.18 * open_
    d.arc([S(cx - s * 0.26), S(cy - s * 0.62 - up), S(cx + s * 0.26), S(cy - s * 0.1 - up)], 180, 360, fill=col, width=int(S(s * 0.08)))
    d.line([S(cx - s * 0.26), S(cy - s * 0.36 - up), S(cx - s * 0.26), S(cy - s * 0.05 - up)], fill=col, width=int(S(s * 0.08)))
    d.line([S(cx + s * 0.26), S(cy - s * 0.36 - up), S(cx + s * 0.26), S(cy - s * 0.05)], fill=col, width=int(S(s * 0.08)))
    rrect(d, cx - s * 0.4, cy - s * 0.1, cx + s * 0.4, cy + s * 0.45, s * 0.08, fill=col)
    circle(d, cx, cy + s * 0.13, s * 0.07, fill=ink)
    rrect(d, cx - s * 0.03, cy + s * 0.15, cx + s * 0.03, cy + s * 0.3, 4, fill=ink)

def book(d, cx, cy, s, col, ink=K):
    rrect(d, cx - s * 0.5, cy - s * 0.32, cx - s * 0.02, cy + s * 0.32, s * 0.05, fill=col)
    rrect(d, cx + s * 0.02, cy - s * 0.32, cx + s * 0.5, cy + s * 0.32, s * 0.05, fill=col)
    for k in range(4):
        y = cy - s * 0.18 + k * s * 0.11
        for x0 in (cx - s * 0.42, cx + s * 0.1):
            d.line([S(x0), S(y), S(x0 + s * 0.32), S(y)], fill=ink, width=int(S(max(2, s * 0.025))))

def b1(d, t):
    rot = math.sin(t * 5) * 0.12 * (1 - prog(t, 0, 2.5))
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        dumbbell(d, 540, 520, 520 * e, C, rot)
    pop_line(d, t, 0.15, 540, 900, "¿TU PROPÓSITO", 140, C)
    pop_line(d, t, 0.5, 540, 1060, "PARA 2027", 150, C)
    pop_line(d, t, 1.0, 540, 1230, "ES IR AL GYM?", 160, Y)
    slide_line(d, t, 1.9, 540, 1390, "hay un truco que lo probaron en serio", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "LO PROBARON CON", 110, C)
    n = 226 * ease_out(prog(lt, 0.3, 1.0))
    if lt > 0.3: text_c(d, 540, 450, fmt_num(n), "A", 210, Y)
    pop_line(d, lt, 0.5, 540, 620, "SOCIOS DE UN GYM", 110, C)
    slide_line(d, lt, 0.9, 540, 730, "alumnos y profes de una universidad, 9 semanas", 38, C, kind="SemiBold", dy=25)
    groups = [("A", "audiolibros SOLO en el gym"), ("B", "audiolibros también en casa"), ("C", "sin audiolibros")]
    for i, (L, lab) in enumerate(groups):
        p = prog(lt, 1.3 + i * 0.4, 0.35)
        if p <= 0: continue
        x = lerp(-900, 90, ease_out(p))
        y = 860 + i * 220
        rrect(d, x, y, x + 900, y + 180, 40, fill=K2)
        circle(d, x + 110, y + 90, 60, fill=Y if i == 0 else (70, 70, 70))
        text_c(d, x + 110, y + 90, L, "A", 80, K if i == 0 else C, bg=Y if i == 0 else (70, 70, 70))
        text_l(d, x + 210, y + 90, lab, "Bold", 44, C)
    slide_line(d, lt, 2.8, 540, 1580, SRC, 34, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "EL TRUCO:", 130, C)
    pop_line(d, lt, 0.35, 540, 440, "UNA NOVELA ATRAPANTE", 100, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        headphones(d, 360, 860, 360 * e, C)
        book(d, 360, 890, 150 * e, Y)
    q = back(prog(lt, 1.2, 0.35))
    if q > 0.02:
        op = 1 - ease_out(prog(lt, 2.2, 0.4))
        lock(d, 760, 880, 300 * q, Y, open_=op)
    slide_line(d, lt, 1.8, 540, 1200, "que solo podían escuchar", 48, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.2, 540, 1340, 700, "MIENTRAS ENTRENABAN", fill=Y, ink=K, size=46, h=100)
    slide_line(d, lt, 2.7, 540, 1480, "si querían saber cómo seguía, tenían que ir", 40, C, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "¿RESULTADO?", 140, C)
    p = ease_out(prog(lt, 0.4, 1.0))
    base = 1420
    bars = [(260, 1.0, "C", "sin nada", (90, 90, 90)), (540, 1.51 / 1.29, "B", "en casa", mix(K, Y, 0.55)), (820, 1.51, "A", "solo gym", Y)]
    for x, v, L, lab, col in bars:
        h = 420 * v * p
        rrect(d, x - 100, base - h, x + 100, base, 24, fill=col)
        text_c(d, x, base + 60, L, "A", 70, C)
        text_c(d, x, base + 125, lab, "SemiBold", 36, G)
    q = back(prog(lt, 1.4, 0.35))
    if q > 0.02:
        text_c(d, 820, base - 634 - 85, "+51%", "A", 130, Y, scale=q)
    slide_line(d, lt, 1.9, 540, 470, "fue 51% más veces que el grupo sin nada", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.3, 540, 530, "y 29% más que el que lo tenía en casa", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1660, SRC, 34, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    stamp(d, lt, 0.25, 540, 400, 300, 140, "61%", fill=Y, ink=K, size=200)
    pop_line(d, lt, 0.8, 540, 680, "PAGÓ PARA QUE", 130, C)
    pop_line(d, lt, 1.05, 540, 830, "SE LO BLOQUEEN", 140, R)
    e = back(prog(lt, 1.3, 0.35))
    if e > 0.02:
        headphones(d, 420, 1100, 220 * e, C)
        lock(d, 680, 1110, 200 * e, Y)
    slide_line(d, lt, 1.8, 540, 1340, "al final, la mayoría eligió pagar", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.0, 540, 1400, "para que el audiolibro ande solo en el gym", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.5, 540, 1520, SRC, 34, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 320, "ATÁ LO QUE TE GUSTA", 120, C)
    slide_line(d, lt, 0.35, 540, 460, "A LO QUE TE CUESTA", 120, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        heart(d, 330, 760, 200 * e, R)
        dumbbell(d, 750, 760, 280 * e, C)
    pr = ease_out(prog(lt, 0.8, 0.5))
    if pr > 0:
        x1 = lerp(430, 620, pr)
        d.line([S(430), S(745), S(x1), S(745)], fill=Y, width=S(16))
    slide_line(d, lt, 1.1, 540, 980, "tu serie, solo en la cinta", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.3, 540, 1040, "tu podcast, solo lavando los platos", 44, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.7, 540, 1210, "¿VOS QUÉ", 130, C)
    pop_line(d, lt, 1.9, 540, 1350, "LE ATARÍAS?", 150, Y)
    slide_line(d, lt, 2.3, 540, 1480, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump"); ev(0.15, "pop", -0.3); ev(0.5, "pop", 0.3); ev(1.0, "thump"); ev(1.9, "tap")
ev(4.1, "tap")
for k in range(8): ev(4.3 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(4.5, "pop"); ev(4.9, "tap")
for i in range(3): ev(5.3 + i * 0.4, "swipe", -0.3)
ev(8.1, "tap"); ev(8.35, "pop"); ev(8.5, "pop", -0.4); ev(9.2, "pop", 0.4); ev(9.8, "tap"); ev(10.2, "click"); ev(10.2, "ding")
ev(12.1, "tap"); ev(12.4, "rustle"); ev(13.4, "thump"); ev(13.9, "tap"); ev(14.3, "tap")
ev(16.05, "whoosh"); ev(16.25, "stamp"); ev(16.8, "pop"); ev(17.05, "pop"); ev(17.3, "click", 0.3); ev(17.8, "tap")
ev(20.1, "tap"); ev(20.35, "tap"); ev(20.5, "pop", -0.3); ev(20.55, "pop", 0.3); ev(20.8, "swipe"); ev(21.1, "tap"); ev(21.7, "pop"); ev(21.9, "ding"); ev(22.3, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
