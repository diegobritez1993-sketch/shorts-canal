"""Short 2026-11-29 20:00 — Mente y emociones: charlar con un desconocido en el viaje.
Fuente: Epley y Schroeder, "Mistakenly Seeking Solitude", J. Exp. Psychol.: General 2014
(comunicado Chicago Booth 17/07/2014; BPS Research Digest 15/08/2014; NPR 02/12/2014).
Nueve experimentos; viajeros de tren y colectivo en Chicago: hablar con un desconocido / viajar en silencio / lo de siempre.
Predijeron que hablar sería lo menos agradable; resultó el viaje más positivo, el silencio el peor.
Creían que más de la mitad de los desconocidos los iba a rechazar: no le pasó a ninguno de los que tenían que charlar.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

BLUE = (70, 120, 230)

def seat(d, cx, cy, s, col=(60, 60, 70)):
    rrect(d, cx - s * 0.45, cy - s * 0.9, cx + s * 0.45, cy + s * 0.1, s * 0.15, fill=col)
    rrect(d, cx - s * 0.5, cy, cx + s * 0.5, cy + s * 0.3, s * 0.1, fill=mix(col, K, 0.3))

def bus_window(d, x0, y0, x1, y1, t):
    rrect(d, x0, y0, x1, y1, 26, fill=(35, 55, 85), outline=C, width=8)
    # edificios que pasan
    span = x1 - x0 - 30
    for k in range(8):
        bx = x0 + 15 + ((k * 130 - t * 260) % (span + 130)) - 130
        bh = 60 + (k * 37) % 90
        xa, xb = max(x0 + 15, bx), min(x1 - 15, bx + 100)
        if xb > xa:
            d.rectangle([S(xa), S(y1 - 15 - bh), S(xb), S(y1 - 15)], fill=(70, 85, 110))

def podium(d, cx, base, order, cols, labels, e, t):
    """order: posición visual (0=1.º centro, 1=2.º izq, 2=3.º der) para cada item."""
    pos = [(cx, 300), (cx - 320, 210), (cx + 320, 140)]
    for i, o in enumerate(order):
        x, h = pos[o]
        h *= e
        rrect(d, x - 130, base - h, x + 130, base, 16, fill=cols[i])
        text_c(d, x, base - h + 60, f"{o + 1}", "A", 80 * e, K, bg=cols[i])
        text_c(d, x, base + 60, labels[i], "Black", 34, C)

def b1(d, t):
    sx, sy = shake(t, 1.25, 0.3, 12)
    pop_line(d, t, 0.0, 540, 290, "¿EN EL COLE", 140, C, dur=0.25)
    pop_line(d, t, 0.2, 540, 455, "NO HABLÁS", 140, Y, dur=0.25)
    pop_line(d, t, 0.4, 540, 615, "CON NADIE?", 140, Y, dur=0.25)
    e = ease_out(prog(t, 0.6, 0.4))
    if e > 0.01:
        bus_window(d, 140, 740 - 60 * (1 - e), 940, 960, t)
        for k, x in enumerate((360, 720)):
            seat(d, x, 1260, 200)
            person(d, x, 1150, 260, C)
            phone(d, x + 10, 1180, 60, 105, body=K2, outline=Y)
    stamp(d, t, 1.05, 540, 1500, 330, 95, "MIRÁ ESTO", fill=R, ink=C, size=105)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "EXPERIMENTO EN", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "TRENES Y COLES", 130, Y)
    slide_line(d, lt, 0.5, 540, 520, "de Chicago (EE.UU.), al azar:", 46, C, kind="SemiBold", dy=25)
    rows = [("HABLAR CON UN DESCONOCIDO", BLUE), ("VIAJAR EN SILENCIO", (90, 90, 90)), ("LO DE SIEMPRE", (60, 60, 60))]
    for k, (txt, col) in enumerate(rows):
        p = ease_out(prog(lt, 0.9 + k * 0.45, 0.35))
        if p > 0:
            x = lerp(-900, 110, p)
            y = 640 + k * 200
            rrect(d, x, y, x + 860, y + 150, 40, fill=col)
            circle(d, x + 85, y + 75, 45, fill=C)
            text_c(d, x + 85, y + 75, str(k + 1), "A", 60, K, bg=C)
            text_l(d, x + 160, y + 75, txt, "Black", 37 if k == 0 else 46, C)
    slide_line(d, lt, 2.6, 540, 1330, "y después contaron cómo les fue", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1420, "Epley y Schroeder, Univ. de Chicago, 2014", 34, G, kind="SemiBold", dy=20)

LABELS = ["HABLAR", "SILENCIO", "LO DE SIEMPRE"]
COLS = [BLUE, (150, 150, 150), (110, 110, 110)]

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "ANTES CREÍAN QUE", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "HABLAR IBA A", 130, C)
    pop_line(d, lt, 0.5, 540, 560, "SER LO PEOR", 150, R)
    e = back(prog(lt, 0.9, 0.5))
    if e > 0.02:
        podium(d, 540, 1150, [2, 0, 1], COLS, LABELS, e, lt)
    if lt > 1.6:
        # cara preocupada sobre "hablar"
        bubble(d, 840, 860 - 20 * math.sin(lt * 3), 150, C)
    slide_line(d, lt, 2.0, 540, 1340, "pensaban que el silencio era mejor", 46, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "PERO PASÓ", 120, C)
    pop_line(d, lt, 0.3, 540, 450, "AL REVÉS", 160, Y)
    p = ease_in_out(prog(lt, 0.8, 0.7))
    # transición del podio: hablar sube a 1.º, silencio baja a 3.º
    pos = {0: (540, 300), 1: (220, 210), 2: (860, 140)}
    start = [2, 0, 1]; end = [0, 2, 1]
    base = 1150
    for i in range(3):
        (xa, ha), (xb, hb) = pos[start[i]], pos[end[i]]
        x, h = lerp(xa, xb, p), lerp(ha, hb, p)
        rrect(d, x - 130, base - h, x + 130, base, 16, fill=COLS[i])
        rank = (end if p > 0.5 else start)[i] + 1
        text_c(d, x, base - h + 60, f"{rank}", "A", 80, K, bg=COLS[i])
        text_c(d, x, base + 60, LABELS[i], "Black", 34, C)
    if p >= 1:
        e = back(prog(lt, 1.5, 0.4))
        if e > 0.02:
            for k in range(8):
                a = k / 8 * math.tau + lt
                circle(d, 540 + math.cos(a) * 200 * e, 760 + math.sin(a) * 60 * e, 10, fill=Y)
    pop_line(d, lt, 1.8, 540, 1340, "EL MEJOR VIAJE", 130, GREEN)
    slide_line(d, lt, 2.2, 540, 1460, "fue el que charlaron; el peor, en silencio", 44, C, kind="SemiBold", dy=25)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "¿Y SI TE IGNORAN?", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "creían que más de la mitad", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.45, 540, 460, "no les iba a dar bola", 48, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        fr = 0.55 * ease_out(prog(lt, 0.7, 0.8))
        crossed = prog(lt, 1.7, 0.3)
        donut(d, 540, 760, 200 * e, fr, "+50%", col=R)
    stamp(d, lt, 1.9, 540, 1130, 420, 110, "NO LE PASÓ A NINGUNO", fill=Y, size=96)
    slide_line(d, lt, 2.5, 540, 1290, "de los que se animaron a charlar", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1380, "Epley y Schroeder, J. Exp. Psychol.: General 2014", 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 280, "EL OTRO TAMBIÉN", 120, C)
    slide_line(d, lt, 0.25, 540, 410, "QUIERE CHARLAR", 120, Y)
    slide_line(d, lt, 0.45, 540, 510, "pero cree que vos no", 48, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        person(d, 380, 820, 300 * e, C)
        person(d, 700, 820, 300 * e, BLUE)
        if lt > 1.0:
            bubble(d, 470 + 8 * math.sin(lt * 4), 640, 130, Y)
        if lt > 1.3:
            bubble(d, 790 + 8 * math.sin(lt * 4 + 1), 610, 130, C)
    pop_line(d, lt, 1.5, 540, 1080, "DECÍ HOLA", 150, Y)
    pop_line(d, lt, 1.9, 540, 1260, "¿LE HABLARÍAS? ¿SÍ O NO?", 84, C)
    pill(d, lt, 2.3, 540, 1390, 560, "CONTAME ABAJO", fill=GREEN, ink=K, size=46, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.2, "pop", 0.3); ev(0.4, "thump"); ev(0.6, "rustle")
ev(0.85, "stamp")
ev(1.2, "buzz", -0.3)
ev(4.1, "tap"); ev(4.3, "pop"); ev(4.5, "tap")
ev(4.9, "swipe", -0.4); ev(5.35, "swipe", -0.2); ev(5.8, "swipe", 0.1)
ev(6.6, "tap"); ev(6.8, "tap")
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.5, "thump")
ev(8.9, "whoosh"); ev(9.6, "pop", 0.5); ev(10.0, "tap")
ev(12.1, "tap"); ev(12.3, "thump")
ev(12.8, "whoosh"); ev(13.5, "ding"); ev(13.55, "shimmer"); ev(13.8, "pop"); ev(14.2, "tap")
ev(16.1, "tap"); ev(16.3, "tap", -0.2); ev(16.45, "tap", 0.2)
for k in range(9): ev(16.7 + k * 0.09, "tick", 0.3 if k % 2 else -0.3)
ev(17.7, "stamp"); ev(18.5, "tap"); ev(18.7, "tap")
ev(20.05, "tap"); ev(20.25, "tap"); ev(20.45, "tap"); ev(20.6, "pop", -0.3); ev(20.65, "pop", 0.3)
ev(21.0, "pop", -0.2); ev(21.3, "pop", 0.2); ev(21.5, "thump"); ev(21.9, "pop"); ev(22.3, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
