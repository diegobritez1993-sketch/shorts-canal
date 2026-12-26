"""Short 2026-12-26 20:00 — Chicos y pantallas.
Suecia llenó las aulas de pantallas y ahora vuelve al libro de papel.
Fuente: AP, sept. 2023 ("Sweden brings more books and handwriting practice back to its tech-heavy schools");
Gobierno de Suecia, feb. 2024.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "AP, sept. 2023 · Gobierno de Suecia"
BOOKC = [(255, 214, 10), (255, 59, 48), (90, 140, 255), (52, 199, 89), (245, 242, 234)]

def tablet(d, cx, cy, w, h, glow=1.0):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w * 0.08, fill=K2, outline=C, width=8)
    rrect(d, cx - w / 2 + w * 0.07, cy - h / 2 + w * 0.07, cx + w / 2 - w * 0.07, cy + h / 2 - w * 0.07, w * 0.03,
          fill=mix(K2, (90, 140, 255), glow))

def book(d, cx, cy, w, h, col=C, ink=K2):
    hw, hh = w / 2, h / 2
    d.polygon([(S(cx - 6), S(cy - hh + 18)), (S(cx - hw), S(cy - hh)), (S(cx - hw), S(cy + hh)), (S(cx - 6), S(cy + hh + 18))], fill=col)
    d.polygon([(S(cx + 6), S(cy - hh + 18)), (S(cx + hw), S(cy - hh)), (S(cx + hw), S(cy + hh)), (S(cx + 6), S(cy + hh + 18))], fill=col)
    for k in range(5):
        f = 0.2 + k * 0.14
        for side in (-1, 1):
            x0, x1 = cx + side * hw * 0.15, cx + side * hw * 0.85
            y = cy - hh + h * f
            d.line([S(min(x0, x1)), S(y + 6), S(max(x0, x1)), S(y)], fill=ink, width=int(S(max(2, w * 0.012))))

def b1(d, t):
    f = ease_in_out(prog(t, 1.4, 0.5))
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        if f < 0.5:
            sc = e * (1 - f * 2)
            tablet(d, 540, 560, 420 * max(sc, 0.03), 320 * e, glow=0.6 + 0.4 * math.sin(t * 6) ** 2)
        else:
            sc = (f - 0.5) * 2
            book(d, 540, 560, 520 * back(sc), 300, col=C)
    pop_line(d, t, 0.3, 540, 950, "SUECIA LLENÓ", 140, C)
    pop_line(d, t, 0.6, 540, 1100, "EL AULA DE PANTALLAS", 105, C)
    pop_line(d, t, 1.6, 540, 1270, "Y AHORA", 110, C)
    pop_line(d, t, 1.85, 540, 1410, "VUELVE AL LIBRO", 150, Y)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "TABLETS PARA TODOS", 115, C)
    pop_line(d, lt, 0.35, 540, 440, "HASTA EN EL JARDÍN", 125, Y)
    for i in range(3):
        p = back(prog(lt, 0.6 + i * 0.2, 0.35))
        if p < 0.02: continue
        x = 250 + i * 290
        person(d, x, 860, 260 * p, C)
        g = 0.5 + 0.5 * math.sin(lt * 5 + i)
        tablet(d, x, 960, 150 * p, 110 * p, glow=g)
        if lt > 1.3:
            circle(d, x, 960, 95 + 20 * g, outline=mix(K, (90, 140, 255), 0.4 * g), width=5)
    slide_line(d, lt, 1.6, 540, 1200, "las pantallas eran obligatorias", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.75, 540, 1262, "en el preescolar", 46, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.4, 540, 1420, 640, "TODO DIGITAL", fill=(90, 140, 255), ink=C, size=44, h=96)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "Y LA LECTURA", 130, C)
    pop_line(d, lt, 0.3, 540, 465, "BAJÓ", 170, R)
    x0, x1, yt, yb = 190, 890, 640, 1130
    e = ease_out(prog(lt, 0.4, 0.4))
    if e > 0:
        d.line([S(x0 - 40), S(yb), S(x0 - 40 + (x1 - x0 + 120) * e), S(yb)], fill=G, width=S(6))
    def ypos(v): return lerp(yb - 40, yt, (v - 535) / (560 - 535))
    p1 = (x0 + 60, ypos(555)); p2 = (x1 - 60, ypos(544))
    a = back(prog(lt, 0.8, 0.35))
    if a > 0.02:
        circle(d, p1[0], p1[1], 26 * a, fill=Y)
        text_c(d, p1[0], p1[1] - 90, "555", "A", 110, Y, scale=a)
        text_c(d, p1[0], yb + 60, "2016", "Bold", 48, C)
    lp = ease_in_out(prog(lt, 1.2, 0.8))
    if lp > 0:
        d.line([S(p1[0]), S(p1[1]), S(lerp(p1[0], p2[0], lp)), S(lerp(p1[1], p2[1], lp))], fill=R, width=S(14))
    b = back(prog(lt, 2.0, 0.35))
    if b > 0.02:
        circle(d, p2[0], p2[1], 26 * b, fill=R)
        text_c(d, p2[0], p2[1] - 90, "544", "A", 110, R, scale=b)
        text_c(d, p2[0], yb + 60, "2021", "Bold", 48, C)
    slide_line(d, lt, 2.4, 540, 1320, "puntaje de lectura en 4.º grado (PIRLS)", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1400, "la caída tiene varias causas, pero prendió la alarma", 36, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1480, "AP, sept. 2023", 34, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "LA RESPUESTA:", 120, C)
    stamp(d, lt, 0.5, 540, 440, 420, 105, "685 MILLONES", fill=Y, ink=K, size=140)
    slide_line(d, lt, 0.9, 540, 600, "de coronas para comprar libros (2023)", 44, C, kind="SemiBold", dy=20)
    n = int(clamp((lt - 1.0) / 1.6) * 9)
    for k in range(n):
        p = ease_out(prog(lt, 1.0 + k * 0.17, 0.2))
        y = 1250 - k * 62
        w = 420 + (k % 3) * 40
        xo = ((k * 37) % 50) - 25
        yy = lerp(y - 220, y, p)
        rrect(d, 540 - w / 2 + xo, yy - 28, 540 + w / 2 + xo, yy + 28, 10, fill=BOOKC[k % 5])
        d.line([S(540 - w / 2 + xo + 40), S(yy), S(540 + w / 2 + xo - 40), S(yy)], fill=K, width=S(4))
    slide_line(d, lt, 2.6, 540, 1390, "y 500 millones más por año", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.75, 540, 1450, "en 2024 y 2025", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.9, 540, 1530, SRC, 34, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "EL AVISO DE", 120, C)
    pop_line(d, lt, 0.3, 540, 440, "LOS CIENTÍFICOS", 140, Y)
    p = ease_out(prog(lt, 0.6, 0.4))
    if p > 0:
        rrect(d, 100, 620 + 40 * (1 - p), 980, 1150 + 40 * (1 - p), 40, fill=K2)
        text_c(d, 190, 695, "“", "A", 220, Y, alpha=p, bg=K2)
    lines = ["las herramientas digitales", "PERJUDICAN", "en vez de mejorar", "el aprendizaje"]
    for i, ln in enumerate(lines):
        if i == 1:
            pop_line(d, lt, 1.2, 540, 840, ln, 130, R, bg=K2)
        else:
            y = [740, 0, 950, 1030][i]
            slide_line(d, lt, 0.9 + i * 0.25, 540, y, ln, 50, C, kind="Bold", bg=K2, dy=20)
    slide_line(d, lt, 2.2, 540, 1250, "Instituto Karolinska (Suecia), 2023", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.5, 540, 1330, "y el gobierno quiere sacar lo digital a los menores de 6", 34, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1410, SRC, 34, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EN CASA:", 140, C)
    slide_line(d, lt, 0.3, 540, 480, "UN LIBRO DE PAPEL", 130, Y)
    slide_line(d, lt, 0.45, 540, 620, "ANTES DE LA TABLET", 110, Y)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        book(d, 540, 880, 460 * e, 260, col=C)
        fp = prog(lt, 1.1, 0.5)
        if 0 < fp < 1:
            xr = 540 + 230 * math.cos(fp * math.pi)
            d.polygon([(S(546), S(880 - 112)), (S(xr), S(880 - 130)), (S(xr), S(880 + 130)), (S(546), S(880 + 148))], fill=Y)
    pop_line(d, lt, 1.6, 540, 1170, "¿TU HIJO LEE EN PAPEL?", 105, C)
    pill(d, lt, 2.0, 540, 1320, 420, "SÍ O NO", fill=Y, ink=K, size=54, h=110)
    slide_line(d, lt, 2.3, 540, 1450, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.3, "pop", -0.2); ev(0.6, "pop", 0.2); ev(1.4, "rustle"); ev(1.6, "pop"); ev(1.85, "thump")
ev(4.1, "tap"); ev(4.35, "pop"); ev(4.6, "pop", -0.5); ev(4.8, "pop", 0); ev(5.0, "pop", 0.5); ev(5.6, "tap"); ev(5.75, "tap"); ev(6.4, "pop")
ev(8.1, "tap"); ev(8.3, "thump"); ev(8.8, "pop", -0.4); ev(9.2, "swipe", 0.3); ev(10.0, "thump", 0.4); ev(10.4, "tap"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "whoosh"); ev(12.5, "stamp"); ev(12.9, "tap")
for k in range(9): ev(13.0 + k * 0.17, "click", 0.3 if k % 2 else -0.3)
ev(14.6, "tap"); ev(14.75, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.6, "rustle"); ev(16.9, "tap"); ev(17.2, "thump"); ev(17.4, "tap"); ev(17.65, "tap"); ev(18.2, "tap"); ev(18.5, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.45, "pop"); ev(20.6, "pop"); ev(21.1, "rustle"); ev(21.6, "pop"); ev(22.0, "ding"); ev(22.3, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
