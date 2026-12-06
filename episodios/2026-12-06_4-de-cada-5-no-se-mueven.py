"""Short 2026-12-06 20:00 — Chicos y pantallas.
4 de cada 5 adolescentes no se mueven lo suficiente: más del 80% de los escolares de 11 a 17 años
no llega a 1 hora por día de actividad moderada o intensa (85% chicas, 78% varones);
1,6 millones de estudiantes, 146 países, datos 2001-2016.
Fuente: OMS, comunicado 22/11/2019 (Guthold, Stevens, Riley y Bull, Lancet Child & Adolescent Health 2019).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Fuente: OMS / The Lancet Child & Adolescent Health, 2019"

def sneaker(d, cx, cy, s, col):
    """Zapatilla simple con primitivas."""
    rrect(d, cx - s * 0.5, cy + s * 0.05, cx + s * 0.55, cy + s * 0.22, s * 0.08, fill=C)
    d.polygon([(S(cx - s * 0.48), S(cy + s * 0.08)), (S(cx - s * 0.42), S(cy - s * 0.3)), (S(cx - s * 0.1), S(cy - s * 0.32)),
               (S(cx + s * 0.05), S(cy - s * 0.08)), (S(cx + s * 0.5), S(cy - s * 0.02)), (S(cx + s * 0.55), S(cy + s * 0.08))], fill=col)
    for k in range(3):
        x = cx - s * 0.12 + k * s * 0.1
        d.line([S(x), S(cy - s * 0.22 + k * s * 0.05), S(x + s * 0.08), S(cy - s * 0.17 + k * s * 0.05)], fill=K, width=S(8))

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        bounce = abs(math.sin(t * 5)) * 40
        sneaker(d, 540, 560 - bounce, 360 * e, Y)
        d.ellipse([S(400), S(680), S(680), S(710)], fill=(40, 40, 40))
    pop_line(d, t, 0.0, 540, 960, "¿TU HIJO SE MUEVE", 120, C)
    pop_line(d, t, 0.3, 540, 1110, "1 HORA POR DÍA?", 150, Y)
    pop_line(d, t, 1.5, 540, 1320, "4 DE CADA 5", 150, R)
    slide_line(d, t, 1.8, 540, 1440, "adolescentes no llegan", 52, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "LA OMS RECOMIENDA", 110, C)
    slide_line(d, lt, 0.3, 540, 410, "de 5 a 17 años", 48, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        pr = ease_in_out(prog(lt, 0.7, 1.5))
        clock(d, 540, 780, 230 * e, pr, turns=1, fill_deg=360)
        circle(d, 540, 780, 120 * e, fill=K)
        text_c(d, 540, 780, f"{int(pr * 60)}", "A", 130, C)
    pop_line(d, lt, 2.2, 540, 1140, "60 MIN POR DÍA", 160, Y)
    slide_line(d, lt, 2.5, 540, 1270, "de actividad moderada o intensa", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1330, "(que agite la respiración)", 42, C, kind="SemiBold", dy=25)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "MIDIERON A", 110, C)
    sx, sy = shake(lt, 0.6, 0.3, 14)
    pop_line(d, lt, 0.4, 540 + sx, 450 + sy, "1,6 MILLONES", 170, Y, dur=0.28)
    slide_line(d, lt, 0.7, 540, 570, "de estudiantes de 11 a 17 años", 46, C, kind="SemiBold", dy=25)
    # globo con puntitos que aparecen (países)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        R0 = 270 * e
        cx, cy = 540, 930
        circle(d, cx, cy, R0, fill=(24, 34, 50), outline=C, width=6)
        d.arc([S(cx - R0 * 0.55), S(cy - R0), S(cx + R0 * 0.55), S(cy + R0)], 0, 360, fill=(60, 75, 100), width=S(4))
        d.line([S(cx - R0), S(cy), S(cx + R0), S(cy)], fill=(60, 75, 100), width=S(4))
        d.line([S(cx), S(cy - R0), S(cx), S(cy + R0)], fill=(60, 75, 100), width=S(4))
        rnd = random.Random(5)
        n = int(60 * ease_out(prog(lt, 1.0, 1.4)))
        for i in range(n):
            a = rnd.uniform(0, math.tau); r = R0 * math.sqrt(rnd.uniform(0, 0.85))
            circle(d, cx + math.cos(a) * r, cy + math.sin(a) * r, 9, fill=Y)
    pill(d, lt, 2.3, 540, 1300, 520, "146 PAÍSES", fill=Y, ink=K, size=56, h=110)
    slide_line(d, lt, 2.6, 540, 1430, SRC, 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 300, "Y NO LLEGA", 130, C)
    pop_line(d, lt, 0.3, 540, 450, "MÁS DEL 80%", 180, R)
    # 5 personitas: 4 se ponen rojas y se "sientan"
    for i in range(5):
        x = 540 + (i - 2) * 185
        e = back(prog(lt, 0.6 + i * 0.12, 0.35))
        if e < 0.02: continue
        q = ease_in_out(prog(lt, 1.6 + i * 0.15, 0.3)) if i < 4 else 0
        col = mix(GREEN, R, q)
        person(d, x, 850 + 40 * q, 230 * e, col)
        if i == 4 and lt > 1.0:
            circle(d, x, 1030, 18, fill=GREEN)
    slide_line(d, lt, 2.4, 540, 1150, "de los chicos escolarizados", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1215, "no hace la hora diaria de movimiento", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1300, SRC, 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 300, "Y EN LAS CHICAS", 120, C)
    pop_line(d, lt, 0.3, 540, 440, "ES PEOR", 160, Y)
    bars = [("CHICAS", 0.85, R), ("VARONES", 0.78, Y)]
    for i, (lab, v, col) in enumerate(bars):
        y = 660 + i * 260
        p = ease_out(prog(lt, 0.7 + i * 0.4, 1.0))
        text_l(d, 110, y, lab, "A", 80, C)
        rrect(d, 110, y + 60, 970, y + 150, 30, fill=K2)
        if p > 0.01:
            rrect(d, 110, y + 60, 110 + 860 * v * p, y + 150, 30, fill=col)
            text_c(d, 110 + 860 * v * p - 100, y + 105, f"{int(round(v * 100 * p))}%", "A", 80, K, bg=col)
    slide_line(d, lt, 2.4, 540, 1250, "no llegan a la hora diaria", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1330, SRC, 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 480, "TODO SUMA", 160, Y)
    items = ["caminar a la escuela", "bici o pelota afuera", "bailar en casa"]
    for i, it in enumerate(items):
        pill(d, lt, 0.6 + i * 0.2, 540, 650 + i * 120, 680, it.upper(), fill=K2, ink=C, size=40, h=95)
    pop_line(d, lt, 1.6, 540, 1140, "¿CUÁNTO SE MOVIÓ", 120, C)
    pop_line(d, lt, 1.8, 540, 1280, "HOY EL TUYO?", 150, Y)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop"); ev(0.05, "thump"); ev(0.3, "pop", 0.3); ev(1.5, "thump"); ev(1.8, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "pop", 0.3)
for k in range(11): ev(4.7 + k * 0.14, "tick", 0.3 if k % 2 else -0.3)
ev(6.2, "thump"); ev(6.5, "tap"); ev(6.7, "tap")
ev(8.1, "tap"); ev(8.4, "stamp")
ev(8.7, "tap")
for k in range(10): ev(9.0 + k * 0.14, "pop", -0.4 + k * 0.08)
ev(10.3, "pop"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "thump")
for k in range(5): ev(12.6 + k * 0.12, "pop", -0.4 + k * 0.2)
for k in range(4): ev(13.6 + k * 0.15, "click", -0.4 + k * 0.2)
ev(14.4, "tap"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.3, "pop")
for k in range(8): ev(16.7 + k * 0.12, "tick", -0.3)
for k in range(8): ev(17.1 + k * 0.12, "tick", 0.3)
ev(18.4, "tap"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "pop", -0.3); ev(20.8, "pop", 0); ev(21.0, "pop", 0.3)
ev(21.6, "pop", -0.2); ev(21.8, "ding", 0.2)

if __name__ == "__main__":
    main(BEATS_EP)
