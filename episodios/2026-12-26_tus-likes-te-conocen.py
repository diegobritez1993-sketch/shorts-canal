"""Short 2026-12-26 15:00 — Cómo te enganchan las apps.
Tus likes te conocen más que tu pareja.
Fuente: Youyou, Kosinski y Stillwell, PNAS 2015 (PubMed 25583507; Stanford News 12/01/2015).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Youyou, Kosinski y Stillwell, PNAS 2015"

def thumb(d, cx, cy, s, col, ink=K):
    """Mano con pulgar arriba (ícono 'me gusta' genérico)."""
    rrect(d, cx - s * 0.48, cy - s * 0.02, cx - s * 0.3, cy + s * 0.46, s * 0.05, fill=col)
    rrect(d, cx - s * 0.24, cy - s * 0.08, cx + s * 0.36, cy + s * 0.46, s * 0.12, fill=col)
    rrect(d, cx - s * 0.2, cy - s * 0.52, cx + s * 0.03, cy + s * 0.02, s * 0.11, fill=col)
    for k in range(3):
        y = cy + s * (0.07 + k * 0.13)
        d.line([S(cx + s * 0.08), S(y), S(cx + s * 0.34), S(y)], fill=ink, width=int(S(max(2, s * 0.025))))

def chip(d, cx, cy, s, glow):
    for k in range(5):
        o = -s * 0.32 + k * s * 0.16
        for a, b, c2, e in ((cx + o, cy - s * 0.5, cx + o, cy - s * 0.62), (cx + o, cy + s * 0.5, cx + o, cy + s * 0.62),
                            (cx - s * 0.5, cy + o, cx - s * 0.62, cy + o), (cx + s * 0.5, cy + o, cx + s * 0.62, cy + o)):
            d.line([S(a), S(b), S(c2), S(e)], fill=C, width=S(12))
    rrect(d, cx - s * 0.5, cy - s * 0.5, cx + s * 0.5, cy + s * 0.5, s * 0.08, fill=K2, outline=C, width=10)
    rrect(d, cx - s * 0.3, cy - s * 0.3, cx + s * 0.3, cy + s * 0.3, s * 0.05, fill=mix(K2, Y, glow))

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        person(d, 300, 560, 330 * e, C)
        heart(d, 300, 330, 120 * e, R)
        thumb(d, 790, 540, 300 * e, Y)
    pop_line(d, t, 0.2, 545, 520, "VS", 110, G)
    pop_line(d, t, 0.4, 540, 960, "¿TU PAREJA", 150, C)
    pop_line(d, t, 0.7, 540, 1120, "TE CONOCE MÁS", 150, C)
    pop_line(d, t, 1.3, 540, 1290, "QUE TUS LIKES?", 150, Y)
    slide_line(d, t, 2.0, 540, 1440, "lo midieron, y la respuesta asusta", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "LO PROBARON CON", 110, C)
    n = 86220 * ease_out(prog(lt, 0.3, 1.3))
    if lt > 0.3: text_c(d, 540, 470, fmt_num(n), "A", 210, Y)
    pop_line(d, lt, 0.5, 540, 640, "PERSONAS", 120, C)
    slide_line(d, lt, 1.0, 540, 760, "que hicieron un test de personalidad", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.15, 540, 820, "de 100 preguntas", 44, C, kind="SemiBold", dy=25)
    cols, rows = 9, 6
    for r in range(rows):
        for c in range(cols):
            k = r * cols + c
            p = back(prog(lt, 0.4 + k * 0.03, 0.3))
            if p > 0.02:
                person(d, 150 + c * 97.5, 1010 + r * 110, 90 * p, Y if (k * 7) % 11 == 0 else mix(K, C, 0.55))
    slide_line(d, lt, 2.6, 540, 1720, SRC, 34, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "UNA COMPUTADORA", 120, C)
    pop_line(d, lt, 0.3, 540, 440, "LEYÓ SUS LIKES", 150, Y)
    glow = ease_in_out(prog(lt, 1.6, 0.8))
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        chip(d, 540, 930, 300 * e, glow)
    for k in range(6):
        p = ease_in_out(prog(lt, 0.7 + k * 0.18, 0.5))
        if 0 < p < 1:
            side = -1 if k % 2 == 0 else 1
            sx, sy = 540 + side * 470, 700 + k * 90
            thumb(d, lerp(sx, 540, p), lerp(sy, 930, p), 120 * (1 - p * 0.7), C)
    if glow > 0.5:
        text_c(d, 540, 930, "?", "A", 140, K, alpha=clamp((glow - 0.5) * 2), bg=Y)
    slide_line(d, lt, 2.2, 540, 1290, "y adivinó cómo era cada uno", 48, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.6, 540, 1430, 720, "SOLO CON LOS «ME GUSTA»", fill=Y, ink=K, size=42, h=96)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "¿CUÁNTOS LIKES LE", 110, C)
    slide_line(d, lt, 0.25, 540, 390, "ALCANZARON?", 120, Y)
    slide_line(d, lt, 0.4, 540, 490, "para conocerte igual que...", 44, C, kind="SemiBold", dy=20)
    rows = [(10, "un compañero de trabajo", 0.6), (70, "un amigo", 1.4), (150, "tu familia", 2.2)]
    for i, (n, lab, t0) in enumerate(rows):
        y = 660 + i * 260
        p = prog(lt, t0, 0.5)
        if p <= 0: continue
        e = ease_out(p)
        rrect(d, 90, y - 20, 990, y + 200, 36, fill=K2)
        text_c(d, 220, y + 90, str(int(round(n * e))), "A", 150, Y, bg=K2)
        text_l(d, 350, y + 45, lab, "Bold", 44, C)
        w = 560 * n / 300 * ease_out(prog(lt, t0 + 0.15, 0.6))
        rrect(d, 360, y + 110, 360 + max(w, 24), y + 150, 20, fill=Y)
        rrect(d, 360, y + 110, 920, y + 150, 20, outline=mix(K2, C, 0.3), width=3)
    slide_line(d, lt, 2.8, 540, 1520, SRC, 34, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    stamp(d, lt, 0.25, 540, 330, 380, 115, "CON 300 LIKES", fill=Y, ink=K, size=130)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        crack = ease_out(prog(lt, 1.5, 0.3))
        off = 40 * crack
        heart(d, 540, 820, 380 * e, R)
        if crack > 0:
            pts = [(540, 640), (500, 720), (575, 790), (495, 870), (560, 950), (540, 1010)]
            d.line([(S(x), S(y)) for x, y in pts], fill=K, width=int(S(26)))
            d.rectangle([S(540 - off / 2), S(600), S(540 + off / 2), S(1040)], fill=K)
    sx, sy = shake(lt, 1.5, 0.35, 14)
    pop_line(d, lt, 1.7, 540 + sx, 1170 + sy, "TE CONOCE MEJOR", 140, C)
    pop_line(d, lt, 1.95, 540 + sx, 1320 + sy, "QUE TU PAREJA", 150, R)
    slide_line(d, lt, 2.5, 540, 1460, "el usuario promedio tenía unos 227 likes", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1560, SRC, 34, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "CADA LIKE", 150, C)
    slide_line(d, lt, 0.3, 540, 490, "ES UN DATO", 160, Y)
    tp = prog(lt, 0.9, 0.5)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        thumb(d, 540, 830, 260 * e * (1 - 0.12 * math.sin(tp * math.pi)), Y)
    if 0 < tp < 1:
        circle(d, 540, 830, 150 + 160 * tp, outline=mix(K, C, 1 - tp), width=8)
    slide_line(d, lt, 1.1, 540, 1080, "las apps aprenden de todo lo que tocás", 44, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.6, 540, 1250, "¿CUÁNTOS", 130, C)
    pop_line(d, lt, 1.8, 540, 1390, "DISTE HOY?", 150, Y)
    slide_line(d, lt, 2.2, 540, 1520, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.2, "pop", -0.4); ev(0.25, "pop", 0.4)
ev(0.4, "pop", -0.2); ev(0.7, "pop", 0.2); ev(1.3, "thump"); ev(2.0, "tap")
ev(4.1, "tap")
for k in range(10): ev(4.3 + k * 0.13, "tick", 0.3 if k % 2 else -0.3)
ev(4.5, "pop"); ev(5.0, "tap", -0.2); ev(5.15, "tap", 0.2); ev(5.6, "rustle")
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.4, "thump")
for k in range(6): ev(8.7 + k * 0.18 + 0.45, "click", 0.5 if k % 2 else -0.5)
ev(9.6, "shimmer"); ev(10.2, "tap"); ev(10.6, "pop")
ev(12.1, "tap", -0.3); ev(12.25, "tap", 0.3); ev(12.4, "tap")
ev(12.6, "pop", -0.2); ev(13.4, "pop"); ev(14.2, "pop", 0.2); ev(14.8, "tap")
ev(16.05, "whoosh"); ev(16.25, "stamp"); ev(16.6, "pop"); ev(17.5, "thump"); ev(17.7, "pop"); ev(17.95, "pop"); ev(18.5, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "pop"); ev(20.9, "click"); ev(21.1, "tap"); ev(21.6, "pop", -0.2); ev(21.8, "ding"); ev(22.2, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
