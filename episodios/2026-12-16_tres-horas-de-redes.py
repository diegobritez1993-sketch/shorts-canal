"""Short 2026-12-16 20:00 — Chicos y pantallas: más de 3 horas de redes por día
Fuente: U.S. Surgeon General, "Social Media and Youth Mental Health" (aviso oficial, 2023).
- Hasta 95% de los chicos de 13-17 usa redes; 1 de cada 3 dice usarlas "casi constantemente".
- En 2021, los de 8.º y 10.º grado pasaban en promedio 3,5 horas por día en redes (Monitoring the Future).
- Estudio con 6.595 chicos de 12-15 años (EE.UU.): más de 3 h por día → el doble de riesgo de malos resultados
  de salud mental (síntomas de depresión y ansiedad). Es una asociación, no prueba la causa.
- Recomienda: plan familiar de uso, zonas sin tecnología, fomentar amistades cara a cara.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Surgeon General de EE.UU., aviso oficial 2023"

def day_bar(d, x0, y, w, h, hours, hi_col=Y):
    """Barra de 24 h en bloques de 1 hora; 'hours' bloques pintados (admite decimales)."""
    gap = 4
    bw = (w - gap * 23) / 24
    for k in range(24):
        x = x0 + k * (bw + gap)
        rrect(d, x, y, x + bw, y + h, 6, fill=(48, 48, 48))
        f = clamp(hours - k)
        if f > 0.02:
            rrect(d, x, y, x + bw * f, y + h, 6, fill=hi_col)

def b1(d, t):
    e = back(prog(t, 0, 0.4))
    if e > 0.02:
        phone(d, 540, 500, 300 * e, 560 * e, buzz=0.6 if 0.6 < t < 2.4 else 0, t=t)
        if e > 0.9:
            for k, (col, yy) in enumerate([(R, 360), (Y, 470), (C, 580)]):
                p = back(prog(t, 0.5 + k * 0.25, 0.3))
                if p > 0.02:
                    rrect(d, 540 - 110 * p, yy, 540 + 110 * p, yy + 80, 20, fill=col)
    pop_line(d, t, 0.15, 540, 940, "¿CUÁNTAS HORAS", 135, C)
    pop_line(d, t, 0.4, 540, 1100, "DE REDES", 190, Y)
    pop_line(d, t, 0.65, 540, 1260, "USA TU HIJO?", 140, C)
    slide_line(d, t, 1.5, 540, 1410, "hay un número que conviene saber", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 260, "EL PROMEDIO:", 130, C)
    hours = 3.5 * ease_out(prog(lt, 0.5, 1.4))
    txt = f"{hours:.1f}".replace(".", ",")
    pop_line(d, lt, 0.4, 540, 520, f"{txt} HORAS", 210, Y)
    slide_line(d, lt, 0.7, 540, 680, "por día, solo en redes", 52, C, kind="Bold", dy=20)
    if lt > 0.4:
        day_bar(d, 90, 820, 900, 90, hours)
        text_l(d, 90, 960, "0 h", "SemiBold", 34, G)
        text_c(d, 990 - 30, 960, "24 h", "SemiBold", 34, G)
    slide_line(d, lt, 2.2, 540, 1120, "chicos de 8.º y 10.º grado (13 a 16 años)", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.4, 540, 1190, "EE.UU., 2021", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1320, SRC, 32, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 280, "Y 1 DE CADA 3", 140, C)
    for k in range(3):
        p = back(prog(lt, 0.4 + k * 0.2, 0.35))
        if p > 0.02:
            x = 270 + k * 270
            col = Y if k == 1 else (70, 70, 70)
            person(d, x, 640, 300 * p, col)
            if k == 1 and lt > 1.3:
                ph = back(prog(lt, 1.3, 0.3))
                rrect(d, x + 60 - 30 * ph, 640 + 40 - 50 * ph, x + 60 + 30 * ph, 640 + 40 + 50 * ph, 10, fill=C)
    slide_line(d, lt, 1.6, 540, 950, "dice usarlas", 54, C, kind="Bold", dy=20)
    pill(d, lt, 1.9, 540, 1080, 760, "\"CASI TODO EL TIEMPO\"", fill=Y, ink=K, size=54, h=110)
    slide_line(d, lt, 2.5, 540, 1230, "chicos de 13 a 17 años", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1330, SRC, 32, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 260, "CON MÁS DE 3 HORAS", 115, C)
    slide_line(d, lt, 0.3, 540, 380, "6.595 chicos de 12 a 15 años, seguidos en el tiempo", 40, C, kind="SemiBold", dy=20)
    # dos columnas de riesgo: x1 vs x2
    base = 1040
    for x, mult, t0, col, lab in [(330, 1, 0.6, (90, 90, 90), "MENOS HORAS"), (750, 2, 1.1, R, "MÁS DE 3 H")]:
        p = ease_out(prog(lt, t0, 0.6))
        if p <= 0: continue
        h = 230 * mult * p
        rrect(d, x - 120, base - h, x + 120, base, 24, fill=col)
        text_c(d, x, base + 60, lab, "Black", 40, C)
        if p > 0.6:
            text_c(d, x, base - h - 70, f"x{mult}", "A", 100, Y if mult == 2 else C)
    stamp(d, lt, 1.9, 540, 1250, 400, 100, "EL DOBLE DE RIESGO", fill=Y, ink=K, size=96)
    slide_line(d, lt, 2.3, 540, 1410, "de síntomas de depresión y ansiedad", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.5, 540, 1480, "es una relación, no prueba que sea la causa", 38, G, kind="SemiBold", dy=15)
    slide_line(d, lt, 2.7, 540, 1550, SRC, 32, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 260, "¿QUÉ HACER?", 150, C)
    slide_line(d, lt, 0.25, 540, 380, "lo que recomienda el mismo aviso", 46, C, kind="SemiBold", dy=20)
    rows = [("Plan de pantallas", "acordado en familia", 0.5), ("Mesa sin celu", "zona libre de tecnología", 1.0),
            ("Amigos en persona", "plaza, deporte, juntadas", 1.5)]
    for k, (lab, sub, t0) in enumerate(rows):
        e = ease_out(prog(lt, t0, 0.3))
        if e <= 0: continue
        q = ease_out(prog(lt, t0 + 0.35, 0.25))
        toggle_row(d, 110 + (1 - e) * 300, 500 + k * 200, lab, q, sub=sub)
    slide_line(d, lt, 2.5, 540, 1180, SRC, 32, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 290, "SI LO VES MAL,", 140, C)
    slide_line(d, lt, 0.25, 540, 440, "HABLALO", 170, Y)
    slide_line(d, lt, 0.6, 540, 580, "sin retarlo; y si sigue triste o ansioso,", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 0.8, 540, 645, "consultá con un profesional", 44, C, kind="SemiBold", dy=20)
    e = back(prog(lt, 1.0, 0.35))
    if e > 0.02:
        bubble(d, 420, 850, 200 * e, C)
        bubble(d, 660, 820, 170 * e, Y)
    pill(d, lt, 1.6, 540, 1080, 800, "¿CUÁNTAS HORAS USA EL TUYO?", fill=Y, ink=K, size=40, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "whoosh"); ev(0.15, "pop", -0.3); ev(0.4, "thump"); ev(0.65, "pop", 0.3); ev(0.6, "buzz")
ev(0.5, "pop", -0.2); ev(0.75, "pop"); ev(1.0, "pop", 0.2); ev(1.5, "tap")
ev(4.05, "tap"); ev(4.4, "thump")
for k in range(14): ev(4.5 + 1.4 * (1 - (1 - k / 14) ** 0.5), "tick", 0.3 if k % 2 else -0.3)
ev(4.7, "tap"); ev(6.2, "tap"); ev(6.4, "tap"); ev(6.6, "tap")
ev(8.05, "tap"); ev(8.4, "pop", -0.4); ev(8.6, "pop"); ev(8.8, "pop", 0.4); ev(9.3, "click"); ev(9.6, "tap"); ev(9.9, "pop"); ev(10.5, "tap"); ev(10.7, "tap")
ev(12.05, "tap"); ev(12.3, "tap"); ev(12.6, "rustle", -0.3); ev(13.1, "rustle", 0.3); ev(13.7, "stamp"); ev(14.3, "tap"); ev(14.5, "tap"); ev(14.7, "tap")
ev(16.05, "tap"); ev(16.25, "tap")
for k in range(3): ev(16.5 + k * 0.5, "swipe", -0.2 + k * 0.2); ev(16.85 + k * 0.5, "toggle")
ev(18.5, "tap")
ev(20.05, "tap"); ev(20.25, "pop"); ev(20.6, "tap"); ev(20.8, "tap"); ev(21.0, "pop", -0.3); ev(21.1, "pop", 0.3); ev(21.6, "click")

if __name__ == "__main__":
    main(BEATS_EP)
