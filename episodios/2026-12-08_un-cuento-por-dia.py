"""Short 2026-12-08 20:00 — Chicos y pantallas: leerle cuentos y la "brecha del millón de palabras".
Fuente: Logan, Justice, Yumuş y Chaparro-Moreno, "When Children Are Not Read to at Home: The Million Word Gap",
Journal of Developmental and Behavioral Pediatrics 2019 (comunicado Ohio State News 04/04/2019; ScienceDaily 04/04/2019).
30 libros de las listas de los 100 más prestados (libros de cartón y libros ilustrados) de la Biblioteca Metropolitana
de Columbus: libros de cartón ~140 palabras, ilustrados ~228. Palabras escuchadas desde el nacimiento hasta los 5 años:
nunca 4.662; 1-2 veces/semana 63.570; 3-5 veces/semana 169.520; a diario 296.660; 5 libros por día 1.483.300.
Logan: cálculo "probablemente conservador" (los padres también charlan sobre el libro).
Estudio previo de la misma autora: ~1 de cada 4 chicos de una muestra nacional (EE.UU.) nunca escuchaba un cuento.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Logan et al., Ohio State, J. Dev. Behav. Pediatrics, 2019"

def book(d, cx, cy, w, h, openp, col=Y, page=C):
    """Libro que se abre (openp 0..1). w = ancho de una tapa."""
    # tapa izquierda (fija) y derecha (gira)
    rrect(d, cx - w, cy - h / 2, cx, cy + h / 2, 14, fill=col)
    rrect(d, cx - w + 18, cy - h / 2 + 18, cx - 8, cy + h / 2 - 18, 8, fill=page)
    for k in range(4):
        y = cy - h / 2 + 60 + k * (h - 120) / 3.5
        d.line([S(cx - w + 50), S(y), S(cx - 40 - (k % 2) * 40), S(y)], fill=(150, 150, 150), width=S(8))
    rw = w * (2 * openp - 1)
    if rw >= 0:
        rrect(d, cx, cy - h / 2, cx + max(rw, 8), cy + h / 2, 14, fill=col)
        if rw > 30:
            rrect(d, cx + 8, cy - h / 2 + 18, cx + rw - 18, cy + h / 2 - 18, 8, fill=page)
            for k in range(4):
                y = cy - h / 2 + 60 + k * (h - 120) / 3.5
                d.line([S(cx + 40), S(y), S(cx + max(rw - 50 - (k % 2) * 40, 45)), S(y)], fill=(150, 150, 150), width=S(8))
    else:
        rrect(d, cx + rw, cy - h / 2, cx, cy + h / 2, 14, fill=mix(col, K, 0.25))
    d.line([S(cx), S(cy - h / 2), S(cx), S(cy + h / 2)], fill=K, width=S(6))

def floating_words(d, t, t0, n, area, col=C, seed=3):
    rnd = __import__("random").Random(seed)
    words = ["luna", "osito", "gato", "casa", "sol", "rojo", "salta", "agua", "nube", "tren", "pato", "grande"]
    x0, y0, x1, y1 = area
    for k in range(n):
        st = t0 + k * 0.08
        p = prog(t, st, 1.4)
        if p <= 0: continue
        x = rnd.uniform(x0, x1); y = rnd.uniform(y0, y1)
        text_c(d, x, y - p * 60, words[k % len(words)], "Bold", int(rnd.uniform(30, 44)), col, alpha=clamp(p * 3) * (1 - clamp((p - 0.7) / 0.3)))

def b1(d, t):
    pop_line(d, t, 0.0, 540, 235, "¿LE LEÉS UN", 150, C, dur=0.2)
    pop_line(d, t, 0.15, 540, 430, "CUENTO POR DÍA?", 145, Y, dur=0.2)
    e = back(prog(t, 0.3, 0.4))
    if e > 0.02:
        book(d, 540, 800, 260 * e, 340 * e, ease_in_out(prog(t, 0.7, 0.6)))
    floating_words(d, t, 1.2, 10, (260, 620, 820, 760))
    slide_line(d, t, 1.8, 540, 1080, "esto suma antes de que empiece la escuela", 44, C, kind="SemiBold", dy=25)
    pill(d, t, 2.4, 540, 1210, 760, "MIRÁ ESTA CUENTA", fill=Y, ink=K, size=46, h=100)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 240, "CONTARON PALABRAS", 120, C)
    slide_line(d, lt, 0.3, 540, 345, "en 30 de los libros infantiles más prestados", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.4, 540, 400, "de una biblioteca de EE.UU.", 42, Y, kind="SemiBold", dy=25)
    # dos libros cerrados con su número
    for k, (lab, n, sub) in enumerate([("LIBRO DE CARTÓN", 140, "para bebés"), ("LIBRO ILUSTRADO", 228, "de 3 a 5 años")]):
        cx = 300 + k * 480
        p = back(prog(lt, 0.5 + k * 0.4, 0.35))
        if p > 0.02:
            w, h = (180, 200) if k == 0 else (220, 290)
            rrect(d, cx - w / 2 * p, 760 - h / 2 * p, cx + w / 2 * p, 760 + h / 2 * p, 18, fill=Y if k == 0 else R)
            rrect(d, cx - w / 2 * p + 20, 760 - h / 2 * p + 20, cx + w / 2 * p - 20, 760 - h / 2 * p + 70, 10, fill=K)
            circle(d, cx, 790, 40 * p, fill=K)
        q = ease_out(prog(lt, 1.2 + k * 0.4, 0.8))
        if q > 0:
            text_c(d, cx, 1000, f"~{int(n * q)}", "A", 130, C)
            text_c(d, cx, 1090, "palabras", "SemiBold", 40, C)
            text_c(d, cx, 1150, lab, "Black", 34, Y if k == 0 else R)
    slide_line(d, lt, 2.5, 540, 1290, "y calcularon cuántas escucha hasta los 5 años", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1360, SRC, 28, G, kind="SemiBold", dy=20)

def counter_bar(d, lt, t0, y, label, n, col, maxn, dur=1.2):
    q = ease_out(prog(lt, t0, dur))
    if q <= 0: return
    text_l(d, 90, y - 55, label, "Black", 44, C)
    rrect(d, 90, y - 20, 990, y + 30, 25, fill=(45, 45, 45))
    wbar = max(50, 900 * (n / maxn) * q)
    rrect(d, 90, y - 20, 90 + wbar, y + 30, 25, fill=col)
    text_c(d, 840, y - 55, fmt_num(n * q), "A", 60, col)

def b3(d, t):
    lt = t - 8
    pop_line(d, lt, 0.1, 540, 240, "HASTA LOS 5 AÑOS", 130, C)
    slide_line(d, lt, 0.3, 540, 345, "palabras de cuentos que escucha un chico", 44, C, kind="SemiBold", dy=25)
    counter_bar(d, lt, 0.5, 560, "NUNCA LE LEEN", 4662, R, 300000)
    counter_bar(d, lt, 0.9, 730, "1-2 VECES POR SEMANA", 63570, C, 300000)
    counter_bar(d, lt, 1.3, 900, "UN CUENTO POR DÍA", 296660, Y, 300000)
    sx, sy = shake(lt, 2.4, 0.3, 12)
    stamp(d, lt, 2.2, 540 + sx, 1110 + sy, 330, 95, "CASI 300.000", fill=Y, ink=K, size=110)
    slide_line(d, lt, 2.6, 540, 1260, "con solo un cuento por día", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.75, 540, 1330, SRC, 28, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    pop_line(d, lt, 0.1, 540, 240, "¿Y CON 5 POR DÍA?", 130, C)
    # pila de libros que crece
    n = int(clamp((lt - 0.3) / 1.0) * 5 + 0.0001)
    cols = [Y, R, C, GREEN, Y]
    for k in range(n):
        w = 380 - k * 20
        y = 760 - k * 75
        rrect(d, 540 - w / 2 + (k % 2) * 20, y - 32, 540 + w / 2 + (k % 2) * 20, y + 32, 10, fill=cols[k])
        d.line([S(540 - w / 2 + 40 + (k % 2) * 20), S(y), S(540 - w / 2 + 120 + (k % 2) * 20), S(y)], fill=K, width=S(10))
    q = ease_out(prog(lt, 1.3, 1.0))
    if q > 0:
        sx, sy = shake(lt, 2.3, 0.35, 16)
        text_c(d, 540 + sx, 980 + sy, fmt_num(1483300 * q), "A", 190, Y)
    pop_line(d, lt, 2.3, 540, 1130, "CASI 1,5 MILLONES", 110, C)
    slide_line(d, lt, 2.55, 540, 1230, "de palabras antes de llegar al jardín", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1300, "vs. 4.662 si nunca le leen", 46, R, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.85, 540, 1375, SRC, 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    pop_line(d, lt, 0.1, 540, 240, "Y SE QUEDARON CORTOS", 108, C)
    slide_line(d, lt, 0.3, 540, 345, "cuando leés, también charlás del dibujo", 44, Y, kind="SemiBold", dy=25)
    # burbujas de charla alrededor de un libro abierto
    e = back(prog(lt, 0.4, 0.35))
    if e > 0.02:
        book(d, 540, 680, 200 * e, 250 * e, 1.0)
    for k, (bx, by) in enumerate([(230, 560), (850, 560), (250, 820), (830, 820)]):
        p = back(prog(lt, 0.8 + k * 0.2, 0.3))
        if p > 0.02:
            bubble(d, bx, by, 130 * p, C if k % 2 else Y)
    pop_line(d, lt, 2.0, 540, 1050, "1 DE CADA 4 CHICOS", 110, R)
    slide_line(d, lt, 2.3, 540, 1160, "nunca escuchaba un cuento en casa", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.45, 540, 1225, "(estudio previo de la misma autora, EE.UU.)", 34, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1300, "Logan, Ohio State, 2019", 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 250, "UN CUENTO", 150, C)
    slide_line(d, lt, 0.3, 540, 395, "ANTES DE DORMIR", 130, Y)
    p = back(prog(lt, 0.6, 0.35))
    if p > 0.02:
        moon(d, 540, 580, 80 * p)
    slide_line(d, lt, 0.9, 540, 730, "aunque sea el mismo de siempre: suma igual", 42, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.4, 540, 900, "¿CUÁNTOS LE LEÍSTE", 110, C)
    pop_line(d, lt, 1.6, 540, 1020, "ESTA SEMANA?", 120, Y)
    pill(d, lt, 2.1, 540, 1170, 600, "CONTÁ EN COMENTARIOS", fill=C, ink=K, size=40, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop"); ev(0.3, "pop", 0.2); ev(0.75, "rustle")
for k in range(5): ev(1.2 + k * 0.16, "pop", -0.4 + k * 0.2)
ev(1.8, "tap"); ev(2.4, "pop")
ev(4.1, "tap"); ev(4.3, "tap", 0.3); ev(4.4, "tap", -0.3)
ev(4.5, "pop", -0.4); ev(4.9, "pop", 0.4)
for k in range(8): ev(5.2 + k * 0.1, "tick", -0.4 + (k // 4) * 0.8)
ev(6.5, "tap"); ev(6.7, "tap")
ev(8.1, "pop"); ev(8.3, "tap")
for k in range(3):
    ev(8.5 + k * 0.4, "swipe", -0.3 + k * 0.3)
    for j in range(4): ev(8.6 + k * 0.4 + j * 0.2, "tick", 0.3)
ev(10.0, "whoosh"); ev(10.2, "stamp"); ev(10.4, "thump"); ev(10.6, "tap"); ev(10.75, "tap")
ev(12.1, "pop")
for k in range(5): ev(12.3 + k * 0.2, "thump", -0.3 + k * 0.15)
for k in range(10): ev(13.3 + k * 0.1, "tick", 0.2)
ev(14.3, "stamp"); ev(14.35, "thump"); ev(14.55, "tap"); ev(14.7, "tap")
ev(16.1, "pop"); ev(16.3, "tap"); ev(16.4, "rustle")
for k in range(4): ev(16.8 + k * 0.2, "pop", -0.5 + k * 0.33)
ev(18.0, "thump"); ev(18.3, "tap"); ev(18.45, "tap"); ev(18.7, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "shimmer"); ev(20.9, "tap"); ev(21.4, "pop"); ev(21.6, "pop", 0.2); ev(22.1, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
