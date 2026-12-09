"""Short 2026-12-09 15:00 — Curiosidades y hábitos.
¿Cuantas más opciones, mejor? El experimento de las mermeladas (sobrecarga de elección).
Fuente: Iyengar y Lepper, "When choice is demotivating", J. Pers. Soc. Psychol. 79(6), 2000
(cifras vía Psychology Today "Is Choice Overload a Real Thing?" 2016; meta-análisis Scheibehenne et al. 2010).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

JAMS = [(200, 40, 60), (230, 90, 40), (140, 30, 90), (255, 140, 0), (90, 160, 60), (190, 20, 50),
        (240, 180, 40), (120, 60, 140)]

def jar(d, cx, cy, s, col):
    """Frasco de mermelada: cuerpo, tapa y etiqueta."""
    if s < 2: return
    rrect(d, cx - s * 0.42, cy - s * 0.38, cx + s * 0.42, cy + s * 0.5, s * 0.14, fill=col)
    rrect(d, cx - s * 0.46, cy - s * 0.58, cx + s * 0.46, cy - s * 0.36, s * 0.06, fill=C)
    rrect(d, cx - s * 0.3, cy - s * 0.05, cx + s * 0.3, cy + s * 0.25, s * 0.05, fill=C)

def jar_grid(d, t, t0, cx, cy, n, cols, s, gap, stagger=0.03):
    rows = math.ceil(n / cols)
    for i in range(n):
        r, c = divmod(i, cols)
        e = back(prog(t, t0 + i * stagger, 0.3))
        x = cx + (c - (cols - 1) / 2) * gap
        y = cy + (r - (rows - 1) / 2) * gap * 1.15
        jar(d, x, y, s * e, JAMS[i % len(JAMS)])

def b1(d, t):
    jar_grid(d, t, 0.0, 540, 520, 24, 6, 70, 125, stagger=0.02)
    pop_line(d, t, 0.0, 540, 1010, "¿CUÁNTAS MÁS", 135, C)
    pop_line(d, t, 0.15, 540, 1170, "OPCIONES, MEJOR?", 132, Y)
    stamp(d, t, 1.6, 540, 1420, 300, 95, "NO SIEMPRE", fill=R, ink=C, size=120)
    slide_line(d, t, 2.3, 540, 1600, "mirá este experimento", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "UN SUPERMERCADO", 130, C)
    slide_line(d, lt, 0.3, 540, 390, "puso una mesa para probar mermeladas", 44, C, kind="SemiBold", dy=25)
    # mesa izquierda: 24, mesa derecha: 6
    e = ease_out(prog(lt, 0.4, 0.4))
    if e > 0.02:
        rrect(d, 60, 1060, 60 + 440 * e, 1090, 12, fill=C)
        rrect(d, 580, 1060, 580 + 440 * e, 1090, 12, fill=C)
    jar_grid(d, lt, 0.6, 280, 780, 24, 4, 46, 82, stagger=0.025)
    jar_grid(d, lt, 1.4, 800, 940, 6, 3, 70, 120, stagger=0.06)
    pop_line(d, lt, 1.2, 280, 1190, "24 SABORES", 100, Y)
    pop_line(d, lt, 1.9, 800, 1190, "6 SABORES", 100, Y)
    slide_line(d, lt, 2.4, 540, 1340, "a veces una mesa, a veces la otra", 46, C, kind="SemiBold", dy=25)

def bar(d, x, ybase, w, hmax, frac, col):
    if frac <= 0: return
    rrect(d, x - w / 2, ybase - hmax * frac, x + w / 2, ybase, 24, fill=col)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "¿DÓNDE SE FRENABA", 120, C)
    slide_line(d, lt, 0.3, 540, 390, "MÁS GENTE?", 120, C)
    p = ease_in_out(prog(lt, 0.7, 1.3))
    yb, hm = 1250, 620
    bar(d, 330, yb, 260, hm, 0.60 * p, Y)
    bar(d, 750, yb, 260, hm, 0.40 * p, mix(K, C, 0.55))
    if p > 0:
        text_c(d, 330, yb - hm * 0.60 * p - 80, f"{round(60 * p)}%", "A", 130, Y)
        text_c(d, 750, yb - hm * 0.40 * p - 80, f"{round(40 * p)}%", "A", 130, C)
    rrect(d, 120, yb, 960, yb + 10, 4, fill=C)
    pop_line(d, lt, 0.5, 330, 1330, "24", 90, Y)
    pop_line(d, lt, 0.6, 750, 1330, "6", 90, C)
    pill(d, lt, 2.3, 540, 1500, 760, "GANÓ LA MESA GIGANTE", fill=Y, ink=K, size=44, h=100)
    slide_line(d, lt, 2.6, 540, 1640, "Iyengar y Lepper, J. Pers. Soc. Psychol., 2000", 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "PERO...", 130, C)
    slide_line(d, lt, 0.3, 540, 400, "¿CUÁNTOS COMPRARON?", 104, Y)
    e1 = back(prog(lt, 0.6, 0.4))
    e2 = back(prog(lt, 0.9, 0.4))
    p = ease_in_out(prog(lt, 1.0, 1.0))
    if e1 > 0.02: donut(d, 290, 800, 200 * e1, 0.03 * p, f"{round(3 * p)}%", col=R)
    if e2 > 0.02: donut(d, 790, 800, 200 * e2, 0.30 * p, f"{round(30 * p)}%", col=GREEN)
    pop_line(d, lt, 0.8, 290, 1060, "CON 24", 90, C)
    pop_line(d, lt, 1.0, 790, 1060, "CON 6", 90, C)
    stamp(d, lt, 2.2, 540, 1290, 380, 100, "10 VECES MÁS", fill=Y, ink=K, size=130)
    slide_line(d, lt, 2.6, 540, 1460, "con menos opciones se vendió mucho más", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1530, "de los que pararon en cada mesa", 36, G, kind="SemiBold", dy=20)

def qmark_storm(d, lt, cx, cy, t0):
    for k in range(7):
        p = prog(lt, t0 + k * 0.12, 0.35)
        if p <= 0: continue
        a = k / 7 * math.tau + lt * 0.9
        r = 250 + 25 * math.sin(lt * 3 + k)
        text_c(d, cx + math.cos(a) * r, cy + math.sin(a) * r * 0.8, "?", "A", 110, Y if k % 2 else R,
               scale=back(p), alpha=clamp(p * 2.5))

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "¿POR QUÉ?", 140, C)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02: person(d, 540, 760, 300 * e, C)
    qmark_storm(d, lt, 540, 700, 0.5)
    pop_line(d, lt, 1.4, 540, 1130, "TANTAS OPCIONES", 120, C)
    pop_line(d, lt, 1.6, 540, 1270, "TE TRABAN", 140, R)
    slide_line(d, lt, 2.1, 540, 1410, "miedo a elegir mal, y al final no elegís", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1530, "ojo: otros estudios no siempre lo repiten", 36, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 140, C)
    slide_line(d, lt, 0.3, 540, 490, "ACHICÁ A 3", 170, Y)
    # 3 frascos que quedan
    for i in range(3):
        e = back(prog(lt, 0.7 + i * 0.12, 0.3))
        jar(d, 360 + i * 180, 800, 120 * e, JAMS[i * 2])
    slide_line(d, lt, 1.3, 540, 1010, "descartá rápido y elegí entre pocas", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.8, 540, 1180, "¿CUÁNTO TARDÁS EN", 100, C)
    pop_line(d, lt, 2.0, 540, 1300, "ELEGIR UNA PELI?", 110, Y)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
for i in range(0, 24, 4): ev(i * 0.02, "tap", -0.4 + (i % 6) * 0.16)
ev(0.0, "pop", -0.3); ev(0.15, "pop", 0.3); ev(1.4, "whoosh"); ev(1.6, "stamp"); ev(2.3, "tap")
ev(4.1, "tap", -0.2); ev(4.3, "tap", 0.2); ev(4.4, "swipe")
for i in range(8): ev(4.6 + i * 0.075, "click", -0.4)
ev(5.2, "pop", -0.4)
for i in range(6): ev(5.4 + i * 0.06, "click", 0.4)
ev(5.9, "pop", 0.4); ev(6.4, "tap")
ev(8.1, "tap"); ev(8.3, "tap")
for k in range(10): ev(8.7 + k * 0.13, "tick", -0.35 if k % 2 else 0.35)
ev(8.5, "pop", -0.3); ev(8.6, "pop", 0.3); ev(10.3, "ding"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(12.6, "pop", -0.4); ev(12.9, "pop", 0.4)
for k in range(8): ev(13.0 + k * 0.12, "tick", -0.3 if k % 2 else 0.3)
ev(14.0, "whoosh"); ev(14.2, "stamp"); ev(14.6, "tap")
ev(16.1, "thump"); ev(16.3, "pop")
for k in range(7): ev(16.5 + k * 0.12, "pop", -0.5 + k * 0.16)
ev(17.4, "tap"); ev(17.6, "thump"); ev(18.1, "tap"); ev(18.5, "tap", 0.2)
ev(20.1, "tap"); ev(20.3, "pop")
for i in range(3): ev(20.7 + i * 0.12, "pop", -0.4 + i * 0.4)
ev(21.3, "tap"); ev(21.8, "pop", -0.2); ev(22.0, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
