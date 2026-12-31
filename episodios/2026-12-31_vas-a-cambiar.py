"""Short 2026-12-31 20:00 — Mente y emociones.
¿En 10 años vas a ser el mismo? Ilusión del fin de la historia: más de 19.000 personas de 18 a 68 años; unos contaron
cuánto cambiaron en los últimos 10 años, otros predijeron cuánto van a cambiar en los próximos 10: a todas las edades
se predice menos cambio del que se recuerda (personalidad, valores, gustos). 170 adultos: pagarían 61% más por ver
dentro de 10 años a su banda favorita de hoy que lo que otros pagarían hoy por ver a su favorita de hace 10 años.
Fuente: Quoidbach, Gilbert y Wilson, "The end of history illusion", Science 339(6115), 04/01/2013
(Harvard Psychology; BPS The Psychologist / Research Digest).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Quoidbach, Gilbert y Wilson, revista Science, 2013"
PURPLE = (175, 120, 255)

def b1(d, t):
    # vos hoy y vos en 10 años (silueta punteada con signo de pregunta)
    e1 = back(prog(t, 0.0, 0.35))
    if e1 > 0.02: person(d, 330, 620, 380 * e1, C)
    e2 = back(prog(t, 0.35, 0.35))
    if e2 > 0.02:
        person(d, 750, 620, 380 * e2, (60, 60, 60))
        qp = (math.sin(t * 5) + 1) / 2
        text_c(d, 750, 560, "?", "A", 160 * e2, mix(Y, C, qp * 0.3), bg=(60, 60, 60))
    pill(d, t, 0.5, 330, 900, 240, "HOY", size=40, h=76)
    pill(d, t, 0.8, 750, 900, 240, "EN 2036", fill=K2, ink=C, size=40, h=76)
    ap = ease_out(prog(t, 0.6, 0.5))
    if ap > 0:
        d.line([S(470), S(620), S(lerp(470, 600, ap)), S(620)], fill=Y, width=S(12))
        if ap > 0.9:
            d.polygon([(S(600), S(595)), (S(630), S(620)), (S(600), S(645))], fill=Y)
    pop_line(d, t, 0.05, 540, 1090, "¿EN 10 AÑOS VAS A", 135, C)
    pop_line(d, t, 0.3, 540, 1250, "SER EL MISMO?", 160, Y)
    slide_line(d, t, 1.6, 540, 1400, "casi todos creemos que sí", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    n = int(19000 * ease_out(prog(lt, 0.2, 1.4)))
    pop_line(d, lt, 0.0, 540, 280, "MÁS DE", 100, C)
    text_c(d, 540, 440, fmt_num(n), "A", 230, Y) if lt > 0.15 else None
    slide_line(d, lt, 0.4, 540, 600, "PERSONAS DE 18 A 68 AÑOS", 100, C)
    rnd = random.Random(4)
    for k in range(40):
        r, c = divmod(k, 10)
        e = back(prog(lt, 0.5 + rnd.uniform(0, 1.2), 0.3))
        if e < 0.02: continue
        col = Y if k % 7 == 3 else (C if k % 3 else G)
        person(d, 135 + c * 90, 780 + r * 115, 100 * e, col)
    slide_line(d, lt, 2.0, 540, 1330, "las dividieron en dos grupos", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.3, 540, 1430, SRC, 34, G, kind="SemiBold", dy=20)

def arrow(d, x0, y, length, direction, col, thick=40):
    x1 = x0 + direction * length
    d.line([S(x0), S(y), S(x1 - direction * 40), S(y)], fill=col, width=S(thick))
    d.polygon([(S(x1), S(y)), (S(x1 - direction * 70), S(y - 55)), (S(x1 - direction * 70), S(y + 55))], fill=col)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 250, "MIRANDO ATRÁS", 120, C)
    slide_line(d, lt, 0.3, 540, 360, "cuánto cambié en 10 años", 46, C, kind="SemiBold", dy=20)
    a1 = ease_out(prog(lt, 0.5, 0.7))
    if a1 > 0.05: arrow(d, 960, 500, 820 * a1, -1, PURPLE)
    pill(d, lt, 1.1, 540, 590, 280, "MUCHO", fill=PURPLE, ink=K, size=42, h=80)
    slide_line(d, lt, 1.4, 540, 780, "MIRANDO ADELANTE", 120, C)
    slide_line(d, lt, 1.6, 540, 890, "cuánto voy a cambiar en 10 años", 46, C, kind="SemiBold", dy=20)
    a2 = ease_out(prog(lt, 1.8, 0.5))
    if a2 > 0.05: arrow(d, 120, 1030, 230 * a2, 1, Y)
    pill(d, lt, 2.2, 540, 1030, 280, "POQUITO", size=42, h=80)
    pop_line(d, lt, 2.6, 540, 1260, "A TODAS LAS EDADES", 120, R)
    slide_line(d, lt, 2.9, 540, 1380, "esperaban menos cambio del que contaban", 41, C, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    labels = ["PERSONALIDAD", "VALORES", "GUSTOS"]
    for k, lab in enumerate(labels):
        y = 300 + k * 140
        e = ease_out(prog(lt, 0.1 + k * 0.25, 0.3))
        if e <= 0: continue
        rrect(d, 170 + (1 - e) * 80, y - 55, 910, y + 55, 55, fill=K2)
        text_l(d, 230 + (1 - e) * 80, y, lab, "A", 70, C)
        circle(d, 840, y, 36, fill=Y)
        d.line([S(822), S(y), S(836), S(y + 16)], fill=K, width=S(9))
        d.line([S(836), S(y + 16), S(862), S(y - 14)], fill=K, width=S(9))
    slide_line(d, lt, 1.0, 540, 760, "en las tres pasó lo mismo", 46, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.5, 540, 950, "SE LLAMA", 100, C)
    stamp(d, lt, 1.9, 540, 1140, 470, 105, "ILUSIÓN DEL", fill=Y, size=115)
    pop_line(d, lt, 2.2, 540, 1330, "FIN DE LA HISTORIA", 125, Y)
    slide_line(d, lt, 2.6, 540, 1460, "creer que ya sos tu versión final", 46, C, kind="SemiBold", dy=25)

def ticket(d, cx, cy, w, h, col, label):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 24, fill=col)
    for side in (-1, 1):
        circle(d, cx + side * w / 2, cy, h * 0.16, fill=K)
    for k in range(7):
        yy = cy - h / 2 + 16 + k * (h - 32) / 7
        d.rectangle([S(cx + w * 0.22 - 3), S(yy), S(cx + w * 0.22 + 3), S(yy + (h - 32) / 14)], fill=K)
    text_c(d, cx - w * 0.12, cy, label, "A", h * 0.3, K, bg=col)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "¿Y LA PLATA?", 140, C)
    slide_line(d, lt, 0.35, 540, 370, "170 adultos y su banda favorita", 46, C, kind="SemiBold", dy=20)
    e1 = back(prog(lt, 0.6, 0.35))
    if e1 > 0.02: ticket(d, 540, 560, 560 * e1, 170 * e1, (90, 90, 90), "LA DE ANTES")
    slide_line(d, lt, 0.9, 540, 700, "lo que pagarían hoy por ver a la de hace 10 años", 38, G, kind="SemiBold", dy=15)
    g = ease_out(prog(lt, 1.3, 0.6))
    if g > 0.02:
        sc = lerp(1.0, 1.4, g)
        ticket(d, 540, 900, 560 * sc, 170 * sc, Y, "LA DE HOY")
    slide_line(d, lt, 1.6, 540, 1080, "lo que pagarían por verla dentro de 10 años", 38, C, kind="SemiBold", dy=15)
    sx, sy = shake(lt, 2.2, 0.35, 14)
    pop_line(d, lt, 2.0, 540 + sx, 1270 + sy, "61% MÁS", 190, Y, dur=0.28)
    slide_line(d, lt, 2.6, 540, 1420, "como si sus gustos de hoy fueran para siempre", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1500, SRC, 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 320, "VAS A CAMBIAR", 150, C)
    slide_line(d, lt, 0.3, 540, 470, "MÁS DE LO QUE CREÉS", 120, Y)
    slide_line(d, lt, 0.7, 540, 600, "ojo con las decisiones \"para siempre\"", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        person(d, 380, 820, 220 * e, G)
        person(d, 700, 820, 220 * e, Y)
        arrow(d, 470, 830, 140 * ease_out(prog(lt, 0.8, 0.4)) + 1, 1, C, thick=20)
    pop_line(d, lt, 1.5, 540, 1100, "¿EN QUÉ CAMBIASTE", 120, C)
    pop_line(d, lt, 1.7, 540, 1250, "DESDE 2016?", 150, Y)
    slide_line(d, lt, 2.1, 540, 1390, "contame en los comentarios", 46, C, kind="SemiBold", dy=25)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.4); ev(0.05, "thump"); ev(0.35, "pop", 0.4); ev(0.5, "tap", -0.4); ev(0.6, "swipe"); ev(0.8, "tap", 0.4); ev(1.6, "tap")
ev(4.0, "tap")
for k in range(14): ev(4.2 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(4.4, "tap"); ev(5.6, "thump")
for k in range(10): ev(4.6 + k * 0.12, "pop", -0.6 + k * 0.13)
ev(6.0, "tap"); ev(6.3, "tap")
ev(8.1, "tap"); ev(8.3, "tap"); ev(8.5, "swipe", 0.4); ev(9.1, "pop")
ev(9.4, "tap"); ev(9.6, "tap"); ev(9.8, "swipe", -0.4); ev(10.2, "pop"); ev(10.6, "thump"); ev(10.9, "tap")
ev(12.1, "click", -0.3); ev(12.35, "click"); ev(12.6, "click", 0.3)
ev(13.0, "tap"); ev(13.5, "pop"); ev(13.7, "whoosh"); ev(13.9, "stamp"); ev(14.2, "pop"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.35, "tap"); ev(16.6, "pop"); ev(16.9, "tap"); ev(17.3, "shimmer"); ev(17.6, "tap")
ev(18.0, "pop"); ev(18.2, "thump"); ev(18.6, "tap"); ev(18.8, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "pop", -0.3); ev(20.6, "pop", 0.3); ev(20.8, "swipe"); ev(21.5, "pop"); ev(21.7, "thump"); ev(22.1, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
