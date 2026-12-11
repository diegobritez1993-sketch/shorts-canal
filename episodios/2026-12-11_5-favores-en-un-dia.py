"""Short 2026-12-11 20:00 — Mente y emociones: 5 actos de bondad en un solo día.

Fuente:
- Lyubomirsky, Sheldon y Schkade, "Pursuing happiness: The architecture of sustainable change",
  Review of General Psychology 9(2), 111-131, 2005. Estudiantes hicieron 5 actos de bondad por semana durante 6 semanas;
  un grupo los hacía todos en un solo día, otro repartidos en la semana, y un grupo control. Solo el grupo de "todos en
  un día" mostró un aumento significativo del bienestar. Explicación propuesta: actos chiquitos repartidos se confunden
  con lo de siempre y cuesta notarlos/saborearlos. (APA Monitor, oct. 2006; Greater Good in Action, UC Berkeley.)
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

PINK = (255, 105, 140)
DAYS = ["L", "M", "M", "J", "V", "S", "D"]

def gift(d, cx, cy, s, col=Y, ribbon=R, lid=0.0):
    rrect(d, cx - s * 0.5, cy - s * 0.25, cx + s * 0.5, cy + s * 0.5, s * 0.06, fill=col)
    d.rectangle([S(cx - s * 0.08), S(cy - s * 0.25), S(cx + s * 0.08), S(cy + s * 0.5)], fill=ribbon)
    ly = cy - s * 0.25 - lid * s * 0.5
    rrect(d, cx - s * 0.58, ly - s * 0.18, cx + s * 0.58, ly, s * 0.05, fill=mix(col, C, 0.25))
    d.rectangle([S(cx - s * 0.08), S(ly - s * 0.18), S(cx + s * 0.08), S(ly)], fill=ribbon)
    circle(d, cx - s * 0.16, ly - s * 0.26, s * 0.12, outline=ribbon, width=max(2, int(s * 0.06)))
    circle(d, cx + s * 0.16, ly - s * 0.26, s * 0.12, outline=ribbon, width=max(2, int(s * 0.06)))

def week_row(d, x0, y, cw, label_col=C, hl=None):
    for i, dl in enumerate(DAYS):
        x = x0 + i * cw
        rrect(d, x + 6, y, x + cw - 6, y + 80, 18, fill=K2, outline=Y if hl == i else None, width=5)
        text_c(d, x + cw / 2, y + 40, dl, "Black", 40, label_col, bg=K2)

def b1(d, t):
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        beat = 1 + 0.07 * max(0, math.sin(t * 7)) if t > 0.5 else 1
        heart(d, 540, 560, 300 * e * beat, R)
        for k in range(6):
            tt = (t * 0.6 + k / 6) % 1.0
            a = k / 6 * math.tau
            r = 230 + tt * 140
            heart(d, 540 + math.cos(a) * r, 560 + math.sin(a) * r * 0.8, 50 * (1 - tt), mix(K, PINK, 1 - tt))
    pop_line(d, t, 0.2, 540, 1000, "¿QUERÉS SENTIRTE", 135, C)
    pop_line(d, t, 0.5, 540, 1160, "MEJOR?", 190, Y)
    slide_line(d, t, 1.3, 540, 1330, "hacé algo... por otro", 56, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "EXPERIMENTO:", 110, C)
    pop_line(d, lt, 0.35, 540, 430, "5 FAVORES", 160, Y)
    slide_line(d, lt, 0.6, 540, 560, "por semana, durante 6 semanas", 50, C, kind="SemiBold", dy=25)
    # calendario de 6 semanas que se llena
    for w in range(6):
        p = ease_out(prog(lt, 0.8 + w * 0.25, 0.25))
        if p <= 0: continue
        y = 660 + w * 105
        text_l(d, 110, y + 40, f"SEM {w + 1}", "Black", 34, G)
        for k in range(5):
            q = back(prog(lt, 0.85 + w * 0.25 + k * 0.04, 0.2))
            if q > 0.02:
                gift(d, 400 + k * 125, y + 45, 70 * q)
    slide_line(d, lt, 2.6, 540, 1350, "actos de bondad: ayudar, regalar, dar una mano", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1450, "Lyubomirsky, Sheldon y Schkade, Rev. Gen. Psychology, 2005", 30, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "3 GRUPOS", 140, C)
    slide_line(d, lt, 0.3, 540, 410, "de estudiantes", 50, C, kind="SemiBold", dy=25)
    rows = [("A", "LOS 5 EN UN SOLO DÍA", Y), ("B", "REPARTIDOS EN LA SEMANA", C), ("C", "NADA ESPECIAL (CONTROL)", G)]
    for i, (lt_, txt, col) in enumerate(rows):
        p = ease_out(prog(lt, 0.6 + i * 0.45, 0.35))
        if p <= 0: continue
        x0 = 90 - (1 - p) * 900
        y = 560 + i * 230
        rrect(d, x0, y, x0 + 900, y + 180, 40, fill=K2)
        circle(d, x0 + 100, y + 90, 60, fill=col)
        text_c(d, x0 + 100, y + 90, lt_, "A", 70, K, bg=col)
        text_l(d, x0 + 190, y + 90, txt, "Black", 40, C)
    slide_line(d, lt, 2.4, 540, 1330, "¿cuál terminó más feliz?", 56, Y, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "GANÓ EL GRUPO A:", 110, C)
    slide_line(d, lt, 0.3, 540, 410, "TODO EN UN DÍA", 120, Y)
    cw = 124
    x0 = 540 - cw * 3.5
    # grupo A: 5 regalos apilados el mismo día
    week_row(d, x0, 980, cw, hl=2)
    for k in range(5):
        q = back(prog(lt, 0.7 + k * 0.12, 0.2))
        if q > 0.02:
            gift(d, x0 + 2.5 * cw, 935 - k * 60, 58 * q)
    # grupo B: repartidos
    week_row(d, x0, 1200, cw)
    for k, i in enumerate((0, 1, 3, 4, 6)):
        q = back(prog(lt, 1.4 + k * 0.08, 0.2))
        if q > 0.02:
            gift(d, x0 + (i + 0.5) * cw, 1155, 52 * q, col=(110, 110, 110), ribbon=(70, 70, 70))
    stamp(d, lt, 2.0, 790, 720, 170, 70, "¡MÁS FELICES!", fill=GREEN, ink=K, size=60)
    slide_line(d, lt, 2.4, 540, 1370, "repartidos (B) y control (C):", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.55, 540, 1435, "sin cambios en su bienestar", 50, R, kind="SemiBold", dy=25)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "¿POR QUÉ?", 140, C)
    slide_line(d, lt, 0.4, 540, 430, "un favor chiquito por día", 52, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.55, 540, 495, "se pierde entre lo de siempre", 52, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.9, 0.35))
    if e > 0.02:
        r = 170 * e
        circle(d, 540, 780, r, fill=K2, outline=Y, width=10)
        for k in range(5):
            a = -math.pi / 2 + k * math.tau / 5 + lt * 0.8
            heart(d, 540 + math.cos(a) * r * 0.55, 780 + math.sin(a) * r * 0.55, 55 * e, PINK)
    slide_line(d, lt, 1.6, 540, 1040, "juntos, SÍ los notás", 70, Y, dy=30)
    slide_line(d, lt, 1.8, 540, 1140, "y te quedan en la cabeza", 52, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1250, "(explicación de los autores)", 32, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 320, "PROBALO:", 120, C)
    slide_line(d, lt, 0.25, 540, 460, "ELEGÍ UN DÍA", 140, Y)
    slide_line(d, lt, 0.6, 540, 590, "y hacé 5 cosas lindas por otros", 50, C, kind="SemiBold", dy=25)
    items = ["UN MENSAJE LINDO", "AYUDAR CON ALGO", "INVITAR UN MATE"]
    for i, it in enumerate(items):
        pill(d, lt, 0.9 + i * 0.25, 540, 720 + i * 115, 620, it, fill=K2, ink=C, size=40, h=92)
    pill(d, lt, 2.0, 540, 1130, 860, "¿QUÉ DÍA ELEGÍS VOS?", fill=R, ink=C, size=50, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.05, "thump")
ev(0.2, "pop", -0.2); ev(0.5, "thump"); ev(1.3, "tap", 0.2)
ev(4.1, "tap"); ev(4.35, "pop"); ev(4.6, "tap", 0.3)
for w in range(6): ev(4.8 + w * 0.25, "pop", -0.4 + w * 0.16)
ev(6.6, "tap", -0.2); ev(6.8, "tap", 0.2)
ev(8.1, "tap"); ev(8.3, "tap", 0.3)
for i in range(3): ev(8.6 + i * 0.45, "swipe", -0.3 + i * 0.3)
ev(10.4, "pop")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(5): ev(12.7 + k * 0.12, "pop", -0.1 + k * 0.05)
for k in range(5): ev(13.4 + k * 0.08, "click", -0.4 + k * 0.2)
ev(14.0, "stamp"); ev(14.4, "tap"); ev(14.55, "tap", 0.3)
ev(16.1, "tap"); ev(16.4, "tap", -0.2); ev(16.55, "tap", 0.2); ev(16.9, "shimmer"); ev(17.6, "thump"); ev(17.8, "tap"); ev(18.2, "tap", 0.2)
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.6, "tap")
for i in range(3): ev(20.9 + i * 0.25, "pop", -0.3 + i * 0.3)
ev(22.0, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
