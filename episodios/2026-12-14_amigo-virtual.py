"""Short 2026-12-14 20:00 — Chicos y pantallas.
Compañeros de IA ("amigos virtuales"): encuesta a 1.060 adolescentes de 13-17 (EE.UU., abr.-may. 2025);
72% los usó alguna vez, 52% los usa seguido (al menos unas veces al mes); 1 de cada 3 habló de algo serio con la IA
en vez de con una persona; 1 de 3 los encuentra igual o más satisfactorios que charlar con amigos;
80% igual pasa más tiempo con amigos reales; Common Sense recomienda que menores de 18 no usen compañeros de IA.
Fuente: Common Sense Media, "Talk, Trust, and Trade-Offs", jul. 2025 (vía TechCrunch 21/07/2025 y NPR 20/07/2025).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

BLUE = (90, 140, 255)

def bot(d, cx, cy, s, col=BLUE, ink=K, blink=0.0):
    """Robotito genérico: cabeza redondeada, antena y ojos."""
    d.line([S(cx), S(cy - s * 0.42), S(cx), S(cy - s * 0.62)], fill=col, width=int(S(max(3, s * 0.05))))
    circle(d, cx, cy - s * 0.66, s * 0.08, fill=Y)
    rrect(d, cx - s * 0.5, cy - s * 0.42, cx + s * 0.5, cy + s * 0.4, s * 0.18, fill=col)
    for sx in (-1, 1):
        eh = s * 0.1 * (1 - blink) + 2
        rrect(d, cx + sx * s * 0.2 - s * 0.08, cy - s * 0.08 - eh, cx + sx * s * 0.2 + s * 0.08, cy - s * 0.08 + eh, s * 0.06, fill=ink)
    d.arc([S(cx - s * 0.2), S(cy - s * 0.05), S(cx + s * 0.2), S(cy + s * 0.25)], 20, 160, fill=ink, width=int(S(max(3, s * 0.05))))

def chat(d, x, y, w, h, col, right=False):
    rrect(d, x, y, x + w, y + h, 36, fill=col)
    tx = x + w - 30 if right else x + 30
    d.polygon([(S(tx - 20), S(y + h - 10)), (S(tx + 20), S(y + h - 10)), (S(tx + (30 if right else -30)), S(y + h + 26))], fill=col)

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        for k in range(5, 0, -1):
            circle(d, 540, 560, 140 + k * 36 * e, fill=mix(K, (20, 40, 110), 0.07 * (6 - k) * e))
        blink = 1.0 if (t % 1.6) > 1.45 else 0.0
        bot(d, 540, 600, 330 * e, blink=blink)
    p = prog(t, 0.9, 0.3)
    if p > 0:
        sc = back(p)
        chat(d, 700, 320, 230 * sc, 110 * sc, C)
        for i in range(3):
            circle(d, 700 + (55 + i * 60) * sc, 375, 14 * sc * (0.7 + 0.3 * math.sin(t * 8 + i)), fill=K)
    pop_line(d, t, 0.3, 540, 980, "¿TU HIJO LE CUENTA", 120, C)
    pop_line(d, t, 0.6, 540, 1130, "SUS COSAS", 150, Y)
    pop_line(d, t, 0.85, 540, 1280, "A UNA IA?", 150, C)
    slide_line(d, t, 1.6, 540, 1420, "más chicos de los que pensás", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "ENCUESTA A 1.060", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "adolescentes de 13 a 17 años (EE.UU.)", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.4, 0.4))
    fr = 0.72 * ease_in_out(prog(lt, 0.7, 1.3))
    if e > 0.02:
        donut(d, 540, 790, 270 * e, fr, f"{int(round(fr * 100))}%", col=Y)
    pop_line(d, lt, 2.1, 540, 1160, "YA PROBÓ UN", 110, C)
    pop_line(d, lt, 2.3, 540, 1290, "\"AMIGO VIRTUAL\"", 120, Y)
    slide_line(d, lt, 2.6, 540, 1410, "una IA para charlar, no para la tarea", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1470, "Common Sense Media, 2025", 36, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "Y MÁS DE LA MITAD", 115, C)
    slide_line(d, lt, 0.3, 540, 410, "LA USA SEGUIDO", 120, Y)
    # conversación que se va llenando
    for k in range(5):
        p = prog(lt, 0.6 + k * 0.32, 0.25)
        if p <= 0: continue
        sc = back(p)
        right = k % 2 == 1
        w = [520, 420, 600, 360, 480][k] * sc
        y = 540 + k * 150
        if right:
            chat(d, 980 - w, y, w, 100, Y, right=True)
        else:
            chat(d, 100, y, w, 100, BLUE)
            if sc > 0.5:
                bot(d, 160, y + 50, 70)
    pill(d, lt, 2.4, 540, 1350, 860, "52% · UNAS VECES AL MES O MÁS", fill=K2, ink=C, size=40, h=100)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "1 DE CADA 3", 150, Y)
    for k in range(3):
        p = back(prog(lt, 0.4 + k * 0.2, 0.35))
        if p > 0.02:
            on = k == 1 and lt > 1.3
            person(d, 260 + k * 280, 700, 300 * p, Y if on else (70, 70, 70))
    if lt > 1.3:
        p = back(prog(lt, 1.3, 0.3))
        chat(d, 600, 430, 200 * p, 90 * p, BLUE, right=True)
        if p > 0.5: bot(d, 690, 475, 60)
    pop_line(d, lt, 1.8, 540, 1000, "HABLÓ DE ALGO SERIO", 105, C)
    pop_line(d, lt, 2.1, 540, 1130, "CON LA IA", 130, Y)
    slide_line(d, lt, 2.5, 540, 1250, "en vez de con una persona", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1320, "Common Sense Media, jul. 2025", 36, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "LO BUENO:", 130, C)
    for k in range(10):
        p = back(prog(lt, 0.3 + k * 0.08, 0.3))
        if p > 0.02:
            x = 160 + (k % 5) * 190
            y = 540 + (k // 5) * 240
            person(d, x, y, 200 * p, GREEN if k < 8 else (70, 70, 70))
    pop_line(d, lt, 1.3, 540, 1000, "8 DE CADA 10", 140, GREEN)
    slide_line(d, lt, 1.6, 540, 1120, "pasan más tiempo con amigos reales", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1230, "amigos virtuales de IA, según los expertos:", 42, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.4, 540, 1330, 760, "NO ANTES DE LOS 18", fill=R, ink=C, size=46, h=100)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL CONSEJO:", 120, C)
    slide_line(d, lt, 0.3, 540, 470, "PREGUNTALE,", 140, Y)
    slide_line(d, lt, 0.45, 540, 610, "SIN RETARLO", 140, Y)
    slide_line(d, lt, 0.9, 540, 730, "qué le cuenta y qué le contesta", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 1.2, 0.35))
    if e > 0.02:
        bubble(d, 540, 920, 220 * e, C)
    pop_line(d, lt, 1.6, 540, 1130, "¿SABÉS SI USA UNA?", 110, C)
    pill(d, lt, 2.0, 540, 1270, 420, "SÍ O NO", fill=Y, ink=K, size=54, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.3, "pop", -0.3); ev(0.6, "thump"); ev(0.85, "pop", 0.3); ev(0.9, "ding", 0.4); ev(1.6, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3)
for k in range(12): ev(4.7 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(6.1, "stamp"); ev(6.3, "pop"); ev(6.6, "tap"); ev(6.8, "tap")
ev(8.1, "tap"); ev(8.3, "pop")
for k in range(5): ev(8.6 + k * 0.32, "pop", 0.4 if k % 2 else -0.4)
ev(10.4, "toggle")
ev(12.1, "thump")
for k in range(3): ev(12.4 + k * 0.2, "pop", (k - 1) * 0.4)
ev(13.3, "ding", 0.3); ev(13.8, "pop"); ev(14.1, "thump"); ev(14.5, "tap"); ev(14.8, "tap")
ev(16.1, "tap")
for k in range(10): ev(16.3 + k * 0.08, "click", 0.4 if k % 2 else -0.4)
ev(17.3, "stamp"); ev(17.6, "tap"); ev(18.3, "buzz"); ev(18.3, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.9, "tap"); ev(21.2, "pop"); ev(21.6, "pop"); ev(22.0, "thump")

if __name__ == "__main__":
    main(BEATS_EP)
