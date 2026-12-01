"""Short 2026-12-01 20:00 — Mente y emociones: 1 hora de ejercicio por semana y la depresión.
Fuente: Harvey et al., "Exercise and the Prevention of Depression: Results of the HUNT Cohort Study",
American Journal of Psychiatry, 03/10/2017 (comunicados UNSW / Black Dog Institute y King's College London).
- 33.908 adultos noruegos (estudio HUNT), seguidos 11 años.
- 12% de los casos de depresión se podrían haber evitado con solo 1 hora de actividad física por semana.
- Ejercicio "de cualquier intensidad"; la mayoría del beneficio se logra en la primera hora semanal (Harvey).
- Los que no hacían ejercicio: 44% más chance de depresión vs. los que hacían 1-2 h por semana.
- No protegió contra la ansiedad (sin asociación).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def shoe(d, cx, cy, s, col=Y, t=0.0):
    """Zapatilla simple que 'camina'."""
    lift = max(0, math.sin(t * 6)) * 20
    y = cy - lift
    d.pieslice([S(cx - s * 0.5), S(y - s * 0.45), S(cx + s * 0.1), S(y + s * 0.15)], 180, 360, fill=col)
    rrect(d, cx - s * 0.5, y - s * 0.16, cx + s * 0.55, y + s * 0.15, s * 0.14, fill=col)
    rrect(d, cx - s * 0.55, y + s * 0.1, cx + s * 0.6, y + s * 0.24, s * 0.07, fill=C)
    for k in range(3):
        d.line([S(cx - s * 0.32 + k * s * 0.11), S(y - s * 0.28 + k * 0.05 * s), S(cx - s * 0.2 + k * s * 0.11),
                S(y - s * 0.32 + k * 0.05 * s)], fill=K, width=S(6))

def calendar(d, cx, cy, s, n):
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, 24, fill=K2, outline=C, width=6)
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy - s / 2 + s * 0.24, 24, fill=R)
    for x in (-0.25, 0.25):
        rrect(d, cx + x * s - 8, cy - s / 2 - 22, cx + x * s + 8, cy - s / 2 + 22, 8, fill=C)
    text_c(d, cx, cy + s * 0.12, str(n), "A", int(s * 0.5), C, bg=K2)

def meter(d, x0, y, label, level, q):
    """Barra de intensidad con tilde verde."""
    rrect(d, x0, y, x0 + 860, y + 140, 40, fill=K2)
    text_l(d, x0 + 50, y + 70, label, "Bold", 46, C)
    for k in range(3):
        col = Y if k < level else (70, 70, 70)
        rrect(d, x0 + 540 + k * 60, y + 95 - k * 25, x0 + 580 + k * 60, y + 110, 8, fill=col)
    if q > 0:
        cx, cy = x0 + 790, y + 70
        circle(d, cx, cy, 38 * back(q), fill=GREEN)
        if q > 0.6:
            d.line([S(cx - 18), S(cy), S(cx - 4), S(cy + 15), S(cx + 20), S(cy - 15)], fill=K, width=S(9), joint="curve")

def b1(d, t):
    pop_line(d, t, 0.0, 540, 270, "¿1 HORA POR SEMANA", 112, C, dur=0.25)
    pop_line(d, t, 0.2, 540, 420, "TE CUIDA LA CABEZA?", 112, Y, dur=0.25)
    slide_line(d, t, 0.45, 540, 540, "lo siguieron durante 11 años", 48, C, kind="SemiBold", dy=25)
    e = back(prog(t, 0.6, 0.4))
    if e > 0.02:
        clock(d, 540, 930, 230 * e, ease_in_out(prog(t, 0.9, 1.3)), turns=1, fill_deg=360)
    if t > 1.0:
        shoe(d, 540, 1290, 200, Y, t)
    stamp(d, t, 2.4, 540, 1620, 420, 95, "ESTO TE INTERESA", fill=R, ink=C, size=90)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "SIGUIERON A", 110, C)
    n = 33908 * ease_out(prog(lt, 0.3, 1.2))
    if lt > 0.3:
        text_c(d, 540, 410, fmt_num(n), "A", 170, Y)
    slide_line(d, lt, 0.6, 540, 540, "adultos en Noruega (estudio HUNT)", 44, C, kind="SemiBold", dy=25)
    for k in range(5):
        e = back(prog(lt, 0.8 + k * 0.1, 0.3))
        if e > 0.02:
            person(d, 180 + k * 180, 800, 220 * e, C if k % 2 else Y)
    e = back(prog(lt, 1.7, 0.35))
    if e > 0.02:
        calendar(d, 540, 1130, 260 * e, int(1 + 10 * ease_out(prog(lt, 1.9, 0.9))))
    slide_line(d, lt, 2.4, 540, 1330, "durante 11 años", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1400, "Harvey et al., American Journal of Psychiatry, 2017", 32, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "CON 1 HORA POR SEMANA", 100, C)
    for i in range(25):
        r, c = divmod(i, 5)
        e = back(prog(lt, 0.3 + i * 0.03, 0.25))
        if e > 0.02:
            lit = i in (6, 12, 18) and lt > 1.5
            col = Y if lit else (75, 75, 75)
            person(d, 220 + c * 160, 520 + r * 150, 140 * e * (1.12 if lit else 1), col)
    sx, sy = shake(lt, 1.9, 0.35, 16)
    pop_line(d, lt, 1.7, 540 + sx, 1330 + sy, "12% DE LOS CASOS", 135, Y, dur=0.28)
    slide_line(d, lt, 2.2, 540, 1450, "de depresión se podrían haber evitado", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1515, "(estimación del estudio, 3 de cada 25)", 36, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "¿Y LA INTENSIDAD?", 115, C)
    pop_line(d, lt, 0.3, 540, 400, "DA IGUAL", 160, Y)
    rows = [("Sin agitarte", 1), ("Agitado y sudando", 2), ("Hasta agotarte", 3)]
    for k, (lab, lv) in enumerate(rows):
        p = ease_out(prog(lt, 0.6 + k * 0.15, 0.3))
        if p > 0:
            meter(d, 110 + (1 - p) * 300, 560 + k * 180, lab, lv, prog(lt, 1.3 + k * 0.35, 0.25))
    slide_line(d, lt, 2.4, 540, 1180, "\"de cualquier intensidad\" sirvió", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.7, 540, 1300, "CAMINAR TAMBIÉN CUENTA", 95, GREEN)

def b5(d, t):
    lt = t - 16
    e = back(prog(lt, 0.0, 0.35))
    if e > 0.02: warning(d, 540, 430, 280 * e)
    pop_line(d, lt, 0.3, 540, 680, "OJO:", 150, C)
    pop_line(d, lt, 0.6, 540, 830, "CON LA ANSIEDAD NO", 120, R)
    slide_line(d, lt, 0.9, 540, 950, "no encontraron que la previniera", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.9, 540, 1110, "SIN NADA DE EJERCICIO:", 90, C)
    sx, sy = shake(lt, 2.4, 0.35, 16)
    pop_line(d, lt, 2.2, 540 + sx, 1250 + sy, "+44% DE RIESGO", 140, Y, dur=0.28)
    slide_line(d, lt, 2.6, 540, 1370, "de depresión vs. los que hacían 1 a 2 h", 42, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 140, C)
    slide_line(d, lt, 0.3, 540, 490, "MOVETE 1 HORA", 130, Y)
    slide_line(d, lt, 0.45, 540, 630, "POR SEMANA", 130, Y)
    slide_line(d, lt, 0.7, 540, 750, "son menos de 9 minutos por día", 46, C, kind="SemiBold", dy=25)
    if lt > 0.9:
        shoe(d, 540, 990, 260 * back(prog(lt, 0.9, 0.35)), Y, t)
    slide_line(d, lt, 1.3, 540, 1180, "si el bajón no se va, hablalo y buscá ayuda", 38, G, kind="SemiBold", dy=20)
    pill(d, lt, 1.8, 540, 1340, 960, "¿CUÁNTO TE MOVISTE ESTA SEMANA?", fill=Y, ink=K, size=44, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.45, "tap"); ev(0.6, "pop")
for k in range(10): ev(0.9 + k * 0.13, "tick", 0.3 if k % 2 else -0.3)
ev(1.2, "tap", -0.4); ev(1.7, "tap", 0.4); ev(2.4, "stamp")
ev(4.1, "tap", -0.3)
for k in range(10): ev(4.3 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(4.6, "tap")
for k in range(5): ev(4.8 + k * 0.1, "pop", -0.6 + k * 0.3)
ev(5.7, "pop")
for k in range(8): ev(5.9 + k * 0.11, "tick")
ev(6.4, "tap"); ev(6.6, "tap", 0.2)
ev(8.1, "tap")
for k in range(8): ev(8.3 + k * 0.09, "pop", -0.5 + k * 0.14)
ev(9.5, "shimmer"); ev(9.9, "thump"); ev(10.2, "tap"); ev(10.4, "tap")
ev(12.1, "tap", -0.3); ev(12.3, "pop", 0.3)
for k in range(3): ev(12.6 + k * 0.15, "swipe", 0.4)
ev(13.3, "ding", -0.3); ev(13.65, "ding"); ev(14.0, "ding", 0.3); ev(14.4, "tap"); ev(14.7, "pop")
ev(16.0, "buzz"); ev(16.3, "pop", -0.2); ev(16.6, "thump"); ev(16.9, "tap")
ev(17.9, "tap"); ev(18.2, "pop"); ev(18.4, "stamp"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.7, "tap")
ev(20.9, "pop"); ev(21.3, "tap"); ev(21.8, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
