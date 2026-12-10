"""Short 2026-12-10 20:00 — Chicos y pantallas: celu/tablet a los 18 meses y retraso para hablar.

Fuente: Ma, Birken et al., "Is handheld screen time use associated with language delay in infants?",
Pediatric Academic Societies Meeting 2017 (Hospital SickKids, Toronto; red TARGet Kids!, 2011-2015).
Comunicado AAP vía ScienceDaily 04/05/2017: 894 chicos de 6 meses a 2 años; a los 18 meses, 20% usaba
dispositivos de mano a diario, 28 min en promedio (según los padres); cada 30 min más de pantalla de mano,
49% más riesgo de retraso del lenguaje expresivo; sin relación con otros aspectos de la comunicación
(interacción social, lenguaje corporal, gestos). Asociación, no causa; se necesita más investigación.
AAP: desaconseja pantallas antes de los 18 meses (salvo videollamadas, política 2016).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SKIN = (230, 190, 150)

def baby(d, cx, cy, s, t=0.0, mouth_open=0.0):
    """Cara de bebé genérica: cabeza, rulito, ojos y boca."""
    circle(d, cx - s * 0.47, cy, s * 0.11, fill=SKIN)
    circle(d, cx + s * 0.47, cy, s * 0.11, fill=SKIN)
    circle(d, cx, cy, s * 0.48, fill=SKIN)
    d.arc([S(cx - s * 0.08), S(cy - s * 0.58), S(cx + s * 0.12), S(cy - s * 0.38)], 180, 470, fill=(120, 80, 50), width=int(S(max(2, s * 0.03))))
    for ex in (-0.17, 0.17):
        circle(d, cx + ex * s, cy - s * 0.05, s * 0.055, fill=K)
    circle(d, cx - s * 0.3, cy + s * 0.12, s * 0.06, fill=(240, 150, 140))
    circle(d, cx + s * 0.3, cy + s * 0.12, s * 0.06, fill=(240, 150, 140))
    mo = s * (0.03 + 0.07 * mouth_open)
    d.ellipse([S(cx - s * 0.08), S(cy + s * 0.2 - mo), S(cx + s * 0.08), S(cy + s * 0.2 + mo)], fill=(150, 60, 60))

def b1(d, t):
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        baby(d, 400, 560, 380 * e)
        ph = back(prog(t, 0.5, 0.35))
        if ph > 0.02:
            phone(d, 720, 650, 170 * ph, 300 * ph, body=(70, 120, 230), outline=C, buzz=1.0 if t > 0.8 else 0, t=t)
    pop_line(d, t, 0.2, 540, 1010, "¿TU BEBÉ YA USA", 125, C)
    pop_line(d, t, 0.45, 540, 1160, "EL CELU?", 165, Y)
    slide_line(d, t, 1.3, 540, 1330, "ojo con sus primeras palabras", 52, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "UN ESTUDIO EN TORONTO", 100, C)
    slide_line(d, lt, 0.3, 540, 390, "siguió a chicos de 6 meses a 2 años", 46, C, kind="SemiBold", dy=25)
    # puntos que se llenan como contador
    p = ease_in_out(prog(lt, 0.5, 1.6))
    n = int(894 * p)
    lit = int(150 * p)
    for k in range(150):
        r_, c_ = divmod(k, 15)
        circle(d, 135 + c_ * 58, 500 + r_ * 58, 19, fill=Y if k < lit else (50, 50, 50))
    sx, sy = shake(lt, 2.15, 0.35, 14)
    pop_line(d, lt, 0.5, 540 + sx, 1180 + sy, fmt_num(n), 220, Y if p >= 1 else C, dur=0.2)
    slide_line(d, lt, 0.7, 540, 1330, "chicos", 60, C, kind="Bold", dy=25)
    slide_line(d, lt, 2.4, 540, 1430, "Hospital SickKids · Pediatric Academic Societies, 2017", 32, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "A LOS 18 MESES", 120, C)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        donut(d, 300, 640, 210 * e, 0.2 * ease_out(prog(lt, 0.6, 0.8)), "1 DE 5")
        clock(d, 790, 640, 170 * e, ease_in_out(prog(lt, 1.6, 1.0)), turns=1, fill_deg=168)
    slide_line(d, lt, 1.2, 300, 910, "lo usaba", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 1.3, 300, 965, "todos los días", 44, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 2.4, 790, 900, "28 MIN", 110, Y)
    slide_line(d, lt, 2.6, 790, 990, "por día en promedio", 40, C, kind="SemiBold", dy=20)
    pill(d, lt, 2.0, 540, 1170, 760, "CELU O TABLET", fill=K2, ink=C, size=44, h=100)
    slide_line(d, lt, 2.2, 540, 1290, "según contaron los padres", 40, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "Y CADA MEDIA HORA MÁS", 100, C)
    slide_line(d, lt, 0.3, 540, 390, "de pantalla en la mano...", 48, C, kind="SemiBold", dy=25)
    stamp(d, lt, 0.9, 540, 600, 270, 120, "+49%", fill=R, ink=C, size=190)
    slide_line(d, lt, 1.3, 540, 790, "más riesgo de retraso", 54, C, kind="Bold", dy=25)
    slide_line(d, lt, 1.45, 540, 860, "para decir palabras", 54, Y, kind="Bold", dy=25)
    e = back(prog(lt, 1.7, 0.4))
    if e > 0.02:
        baby(d, 400, 1120, 260 * e, mouth_open=0.0)
        bubble(d, 690, 1020, 230 * e, (70, 70, 70), ink=(70, 70, 70))
        if lt > 2.4:
            text_c(d, 690, 1035, "?", "A", 80, C, bg=(70, 70, 70))
    slide_line(d, lt, 2.6, 540, 1360, "lenguaje expresivo · Ma, Birken et al., 2017", 32, G, kind="SemiBold", dy=20)

def check(d, cx, cy, s, col=GREEN):
    circle(d, cx, cy, s / 2, fill=col)
    d.line([S(cx - s * 0.22), S(cy), S(cx - s * 0.05), S(cy + s * 0.18), S(cx + s * 0.25), S(cy - s * 0.18)], fill=C, width=int(S(s * 0.1)), joint="curve")

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "OJO, UN DETALLE:", 120, C)
    slide_line(d, lt, 0.3, 540, 390, "en gestos y trato con otros", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.4, 540, 450, "no se vio diferencia", 48, C, kind="SemiBold", dy=25)
    for k, lbl in enumerate(["GESTOS", "TRATO CON OTROS", "LENGUAJE CORPORAL"]):
        p = back(prog(lt, 0.7 + k * 0.25, 0.3))
        if p <= 0.02: continue
        y = 590 + k * 150
        rrect(d, 140, y, 140 + 800 * min(1, p), y + 120, 40, fill=K2)
        if p > 0.8:
            check(d, 220, y + 60, 76)
            text_l(d, 290, y + 60, lbl, "Bold", 46, C)
    pop_line(d, lt, 1.9, 540, 1130, "ES UNA RELACIÓN,", 100, Y)
    pop_line(d, lt, 2.1, 540, 1250, "NO PRUEBA LA CAUSA", 100, Y)
    slide_line(d, lt, 2.5, 540, 1370, "faltan más estudios", 46, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "EL CONSEJO:", 120, C)
    slide_line(d, lt, 0.25, 540, 440, "MENOS PANTALLA", 140, Y)
    slide_line(d, lt, 0.4, 540, 585, "MÁS CHARLA", 140, Y)
    e = back(prog(lt, 0.6, 0.35))
    if e > 0.02:
        person(d, 380, 900, 260 * e, C)
        baby(d, 660, 920, 170 * e, mouth_open=0.5 + 0.5 * math.sin(lt * 10))
        bubble(d, 520, 770, 120 * e, Y)
    slide_line(d, lt, 1.2, 540, 1090, "la AAP aconseja evitar pantallas", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.3, 540, 1145, "antes de los 18 meses (salvo videollamadas)", 40, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.9, 540, 1300, 900, "¿A QUÉ EDAD LE DISTE EL CELU?", fill=R, ink=C, size=42, h=104)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop"); ev(0.2, "pop", -0.3); ev(0.45, "thump"); ev(0.55, "pop", 0.4); ev(0.85, "buzz", 0.4); ev(1.3, "tap")
ev(4.1, "tap"); ev(4.3, "tap", 0.3)
for k in range(14): ev(4.55 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(6.15, "stamp"); ev(4.7, "tap", -0.2); ev(6.4, "tap", 0.2)
ev(8.1, "tap"); ev(8.3, "pop", -0.3); ev(8.6, "shimmer", -0.3)
for k in range(8): ev(9.6 + k * 0.12, "tick", 0.4)
ev(9.2, "tap", -0.3); ev(9.3, "tap", -0.3); ev(10.4, "thump", 0.3); ev(10.6, "tap", 0.3); ev(10.9, "pop"); ev(11.0, "tap")
ev(12.1, "tap"); ev(12.3, "tap", 0.3); ev(12.7, "whoosh"); ev(12.9, "stamp"); ev(13.3, "tap"); ev(13.45, "tap", 0.2); ev(13.7, "pop", -0.3); ev(14.0, "pop", 0.3)
ev(16.1, "thump"); ev(16.3, "tap"); ev(16.4, "tap", 0.3)
for k in range(3): ev(16.7 + k * 0.25, "ding", -0.3 + k * 0.3)
ev(17.9, "pop"); ev(18.1, "pop"); ev(18.5, "tap")
ev(20.1, "tap"); ev(20.25, "pop", -0.2); ev(20.4, "pop", 0.2); ev(20.6, "shimmer"); ev(21.2, "tap"); ev(21.3, "tap", 0.2); ev(21.9, "pop")

if __name__ == "__main__":
    main(BEATS_EP)
