"""Short 2026-12-12 20:00 — Chicos y pantallas: ¿a tu hijo lo molestan por el celu? (ciberacoso).

Fuente:
- Pew Research Center, "Teens and Cyberbullying 2022" (15/12/2022): encuesta online (Ipsos) a 1.316 adolescentes de
  EE.UU. de 13 a 17 años, 14/04 al 04/05/2022. 46% vivió al menos 1 de 6 formas de ciberacoso: insultos ofensivos 32%,
  rumores falsos 22%, imágenes explícitas no pedidas 17%, que alguien que no es el padre/madre le pregunte todo el
  tiempo dónde está, qué hace o con quién 15%, amenazas físicas 10%, imágenes suyas compartidas sin permiso 7%.
  Creen que hacen al menos un buen trabajo frente al acoso online: padres 66%, docentes 40%, redes sociales ~25%
  ("about a quarter"), funcionarios electos 18%.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def msg(d, x0, y, w, h, col, ink, txt, size=40, right=False):
    """Burbuja de chat con texto."""
    rrect(d, x0, y, x0 + w, y + h, h / 2.2, fill=col)
    text_c(d, x0 + w / 2, y + h / 2, txt, "Bold", size, ink, bg=col)

def b1(d, t):
    sx = math.sin(t * 95) * 8 if 0.9 < t < 2.6 else 0
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        phone(d, 540, 560, 330 * e, 600 * e, buzz=1.0 if 0.9 < t < 2.6 else 0.0, t=t)
    for k, (txt, w) in enumerate([("jajaja mirá esto", 240), ("nadie te quiere acá", 270), ("👎", 0)]):
        p = back(prog(t, 0.6 + k * 0.4, 0.25))
        if p <= 0.02 or w == 0: continue
        bw = w * p
        rrect(d, 540 - 135 + sx, 380 + k * 120, 540 - 135 + bw + sx, 380 + k * 120 + 80, 34, fill=R)
        if p > 0.8:
            text_c(d, 540 - 135 + bw / 2 + sx, 420 + k * 120, txt, "Bold", 24, C, bg=R)
    if t > 1.4:
        p = back(prog(t, 1.4, 0.25))
        rrect(d, 405 + sx, 620, 405 + 140 * p + sx, 700, 34, fill=R)
        if p > 0.8: text_c(d, 475 + sx, 660, "• • •", "Black", 26, C, bg=R)
    pop_line(d, t, 0.1, 540, 1030, "¿A TU HIJO", 150, C)
    pop_line(d, t, 0.35, 540, 1190, "LO MOLESTAN", 160, Y)
    pop_line(d, t, 0.6, 540, 1340, "POR EL CELU?", 130, R)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "CASI 1 DE CADA 2", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "adolescentes de 13 a 17 años", 50, C, kind="SemiBold", dy=25)
    fr = 0.46 * ease_out(prog(lt, 0.6, 1.2))
    p = back(prog(lt, 0.4, 0.3))
    if p > 0.02:
        donut(d, 540, 790, 260 * p, fr, f"{round(fr * 100)}%", col=R)
    slide_line(d, lt, 1.9, 540, 1130, "sufrió algún tipo de", 54, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.1, 540, 1250, "ACOSO ONLINE", 140, Y)
    slide_line(d, lt, 2.5, 540, 1420, "Pew Research Center, 1.316 adolescentes de EE.UU., 2022", 30, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "LO MÁS COMÚN:", 130, C)
    rows = [("insultos", 0.32, "32%"), ("rumores falsos", 0.22, "22%"),
            ("controlarlo: “¿dónde estás?, ¿con quién?”", 0.15, "15%"), ("amenazas", 0.10, "10%")]
    for k, (lab, fr, val) in enumerate(rows):
        p = ease_out(prog(lt, 0.5 + k * 0.5, 0.5))
        if p <= 0: continue
        y = 520 + k * 220
        text_l(d, 110, y - 50, lab, "Bold", 42, C)
        rrect(d, 110, y, 970, y + 80, 40, fill=K2)
        w = max(90, 860 * (fr / 0.32) * 0.72 * p)
        rrect(d, 110, y, 110 + w, y + 80, 40, fill=R if k in (0, 3) else Y)
        if p > 0.6:
            text_l(d, 110 + w + 30, y + 40, val, "A", 66, C)
    slide_line(d, lt, 2.8, 540, 1420, "(“control”: de alguien que no es mamá ni papá)", 32, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "¿QUIÉN HACE BIEN", 110, C)
    slide_line(d, lt, 0.3, 540, 390, "SU PARTE?", 110, Y)
    slide_line(d, lt, 0.5, 540, 490, "según los mismos chicos", 46, C, kind="SemiBold", dy=25)
    cols = [("PADRES", 0.66, "66%", Y), ("DOCENTES", 0.40, "40%", C), ("REDES", 0.25, "~25%", R)]
    base = 1250
    for k, (lab, fr, val, col) in enumerate(cols):
        p = ease_out(prog(lt, 0.7 + k * 0.35, 0.6))
        if p <= 0: continue
        x = 240 + k * 300
        h = 620 * fr * p
        rrect(d, x - 95, base - h, x + 95, base, 26, fill=col)
        if p > 0.6:
            text_c(d, x, base - h - 60, val, "A", 80, col)
        text_c(d, x, base + 60, lab, "Black", 40, C)
    if lt > 2.4:
        sx, sy = shake(lt, 2.4, 0.3, 10)
        pop_line(d, lt, 2.4, 540 + sx, 1420 + sy, "LAS REDES: SOLO 1 DE 4", 80, R)
    slide_line(d, lt, 2.8, 540, 1520, "Pew Research Center, “Teens and Cyberbullying 2022”", 30, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "VOS SOS", 130, C)
    pop_line(d, lt, 0.3, 540, 430, "LA PRIMERA LÍNEA", 130, Y)
    # charla tipo chat padre-hijo
    p1 = back(prog(lt, 0.7, 0.3))
    if p1 > 0.02:
        w = 560 * p1
        rrect(d, 970 - w, 620, 970, 740, 50, fill=Y)
        if p1 > 0.8: text_c(d, 970 - w / 2, 680, "¿todo bien en el grupo?", "Bold", 40, K, bg=Y)
    if 1.3 < lt < 2.2:
        p = back(prog(lt, 1.3, 0.2))
        rrect(d, 110, 800, 110 + 180 * p, 900, 50, fill=K2)
        for i in range(3):
            a = 0.5 + 0.5 * math.sin(lt * 10 - i)
            circle(d, 160 + i * 40, 850, 12, fill=mix(K2, C, a))
    p2 = back(prog(lt, 2.2, 0.3))
    if p2 > 0.02:
        w = 620 * p2
        rrect(d, 110, 800, 110 + w, 920, 50, fill=K2)
        if p2 > 0.8: text_c(d, 110 + w / 2, 860, "la verdad… no mucho", "Bold", 40, C, bg=K2)
    slide_line(d, lt, 1.0, 540, 1100, "una pregunta simple", 54, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.15, 540, 1170, "puede abrir la puerta", 54, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 300, "EL CONSEJO:", 120, C)
    slide_line(d, lt, 0.25, 540, 440, "PREGUNTÁ POR EL CHAT", 112, Y)
    slide_line(d, lt, 0.4, 540, 550, "no solo por el cole", 50, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.6, 0.3))
    if e > 0.02:
        heart(d, 540, 760, 200 * e, R)
    slide_line(d, lt, 1.0, 540, 950, "y que sepa que puede contarte", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 1.1, 540, 1010, "sin miedo a que le saques el celu", 46, C, kind="SemiBold", dy=20)
    pill(d, lt, 1.7, 540, 1180, 900, "¿YA LO HABLASTE CON TU HIJO?", fill=R, ink=C, size=46, h=112)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.05, "pop"); ev(0.1, "pop", -0.2); ev(0.35, "thump"); ev(0.6, "pop", 0.3)
ev(0.6, "pop", -0.3); ev(1.0, "pop", 0.2); ev(0.95, "buzz"); ev(1.4, "pop", -0.2); ev(1.8, "buzz", 0.2)
ev(4.1, "tap"); ev(4.3, "tap", 0.2); ev(4.4, "pop")
for k in range(12): ev(4.6 + k * 0.1, "tick", -0.3 + k * 0.05)
ev(5.8, "thump"); ev(5.9, "tap"); ev(6.1, "stamp"); ev(6.5, "click")
ev(8.1, "tap"); ev(8.15, "thump")
for k in range(4): ev(8.5 + k * 0.5, "swipe", -0.3 + k * 0.2); ev(8.85 + k * 0.5, "tap", 0.3)
ev(10.8, "click")
ev(12.1, "tap"); ev(12.3, "tap", 0.2); ev(12.5, "tap", -0.2)
for k in range(3): ev(12.7 + k * 0.35, "swipe", -0.4 + k * 0.4)
ev(14.4, "buzz"); ev(14.45, "stamp"); ev(14.8, "click")
ev(16.1, "tap"); ev(16.3, "thump"); ev(16.7, "pop", 0.4); ev(17.0, "tap"); ev(17.15, "tap", 0.2)
ev(17.3, "click", -0.4); ev(17.7, "click", -0.4); ev(18.2, "pop", -0.4)
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.4, "tap", 0.2); ev(20.6, "thump"); ev(21.0, "tap"); ev(21.1, "tap", 0.2); ev(21.7, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
