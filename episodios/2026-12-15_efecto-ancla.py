"""Short 2026-12-15 15:00 — Curiosidades y hábitos: el efecto ancla (un número al azar cambia tu respuesta)
Fuente: Tversky y Kahneman, "Judgment under Uncertainty: Heuristics and Biases", Science 185, 1974.
Giraban una rueda de la fortuna (0-100) delante de los participantes; luego estimaban el % de países africanos en la ONU.
Medianas: 25% con el número 10 y 45% con el 65. Pagar por acertar no redujo el efecto.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def anchor(d, cx, cy, s, col=Y):
    """Ancla dibujada con primitivas."""
    circle(d, cx, cy - s * 0.42, s * 0.11, outline=col, width=max(6, int(s * 0.05)))
    rrect(d, cx - s * 0.045, cy - s * 0.32, cx + s * 0.045, cy + s * 0.42, s * 0.03, fill=col)
    rrect(d, cx - s * 0.24, cy - s * 0.2, cx + s * 0.24, cy - s * 0.12, s * 0.03, fill=col)
    d.arc([S(cx - s * 0.42), S(cy - s * 0.05), S(cx + s * 0.42), S(cy + s * 0.5)], 15, 165, fill=col, width=int(S(max(8, s * 0.07))))
    for side in (-1, 1):
        x = cx + side * s * 0.4
        d.polygon([(S(x - side * s * 0.02), S(cy + s * 0.05)), (S(x + side * s * 0.09), S(cy + s * 0.16)), (S(x - side * s * 0.1), S(cy + s * 0.2))], fill=col)

def wheel(d, cx, cy, r, ang, hi=None):
    """Rueda de 0 a 95 (20 gajos). ang en grados: el gajo bajo el puntero (arriba) es el que 'sale'."""
    n = 20
    for k in range(n):
        a0 = -90 - 9 + k * 18 + ang
        col = Y if k % 2 == 0 else K2
        if hi is not None and k == hi: col = R
        d.pieslice([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], a0, a0 + 18, fill=col)
    for k in range(n):
        a = math.radians(-90 + k * 18 + ang)
        ink = K if k % 2 == 0 else C
        if hi is not None and k == hi: ink = C
        text_c(d, cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8, str(k * 5), "Black", int(r * 0.12), ink,
               bg=(Y if k % 2 == 0 else K2))
    circle(d, cx, cy, r, outline=C, width=10)
    circle(d, cx, cy, r * 0.22, fill=K, outline=C, width=8)
    # puntero
    d.polygon([(S(cx - 34), S(cy - r - 50)), (S(cx + 34), S(cy - r - 50)), (S(cx), S(cy - r + 26))], fill=C)

def wheel_angle(lt, t0, dur, target_k, turns=3):
    """Ángulo para que gire y frene con el gajo target_k arriba."""
    p = ease_out(prog(lt, t0, dur))
    final = -target_k * 18
    return final - 360 * turns * (1 - p)

def b1(d, t):
    # ancla que cae y se balancea
    e = ease_out(prog(t, 0.0, 0.5))
    sway = math.sin(t * 3) * 6 * (1 if t > 0.5 else 0)
    y = lerp(-200, 470, e)
    if e > 0:
        d.line([S(540), S(0), S(540 + sway * 0.3), S(y - 120)], fill=G, width=S(6))
        anchor(d, 540 + sway, y, 380)
    pop_line(d, t, 0.15, 540, 860, "¿UN NÚMERO AL AZAR", 125, C)
    pop_line(d, t, 0.4, 540, 1020, "TE CAMBIA", 175, Y)
    pop_line(d, t, 0.65, 540, 1180, "LA RESPUESTA?", 140, C)
    slide_line(d, t, 1.5, 540, 1330, "spoiler: sí, aunque no tenga nada que ver", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 250, "GIRARON UNA RULETA", 120, C)
    slide_line(d, lt, 0.25, 540, 370, "delante de cada persona, de 0 a 100", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.1, 0.4))
    if e > 0.02:
        ang = wheel_angle(lt, 0.3, 2.0, 2)
        hi = 2 if lt > 2.3 else None
        wheel(d, 540, 860, 360 * e, ang, hi)
    if lt > 2.3:
        stamp(d, lt, 2.35, 300, 1380, 190, 90, "SALIÓ 10", fill=R, ink=C, size=90)
        slide_line(d, lt, 2.8, 780, 1380, "a otros: 65", 70, Y, kind="Black", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 300, "Y DESPUÉS LA PREGUNTA:", 100, C)
    p = back(prog(lt, 0.3, 0.4))
    if p > 0.02:
        rrect(d, 540 - 470 * p, 470, 540 + 470 * p, 900, 50, fill=K2, outline=Y, width=8)
    if p > 0.6:
        pop_line(d, lt, 0.55, 540, 590, "¿QUÉ % DE LOS PAÍSES", 92, C, bg=K2)
        pop_line(d, lt, 0.75, 540, 700, "DE LA ONU", 92, C, bg=K2)
        pop_line(d, lt, 0.95, 540, 810, "SON AFRICANOS?", 92, Y, bg=K2)
    # globo terráqueo simple
    g = back(prog(lt, 1.4, 0.4))
    if g > 0.02:
        r = 150 * g
        circle(d, 540, 1150, r, fill=(40, 70, 130))
        d.ellipse([S(540 - r * 0.45), S(1150 - r), S(540 + r * 0.45), S(1150 + r)], outline=C, width=S(5))
        d.line([S(540 - r), S(1150), S(540 + r), S(1150)], fill=C, width=S(5))
        circle(d, 540, 1150, r, outline=C, width=8)
    slide_line(d, lt, 2.0, 540, 1400, "nada que ver con la ruleta, ¿no?", 50, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 260, "LO QUE RESPONDIERON", 115, C)
    rows = [(560, "10", 25, 0.5), (980, "65", 45, 1.4)]
    for y, num, pct, t0 in rows:
        e = ease_out(prog(lt, t0, 0.35))
        if e <= 0: continue
        # chip de ruleta
        circle(d, 170, y, 95 * e, fill=R)
        text_c(d, 170, y - 6, num, "A", int(90 * e), C, bg=R)
        text_c(d, 170, y + 125, "ruleta", "SemiBold", 34, G)
        # barra de respuesta
        rrect(d, 320, y - 60, 980, y + 60, 30, fill=K2)
        p = ease_out(prog(lt, t0 + 0.2, 0.9))
        wbar = 660 * pct / 60 * p
        if wbar > 60:
            rrect(d, 320, y - 60, 320 + wbar, y + 60, 30, fill=Y)
        text_c(d, 320 + max(wbar, 60) + 120, y, f"{int(round(pct * p))}%", "A", 100, C, bg=K2)
    slide_line(d, lt, 2.4, 540, 1290, "el número de la ruleta \"tiró\" la respuesta", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1450, "Tversky y Kahneman, Science 1974 (medianas)", 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 300, "Y LO MÁS LOCO:", 120, C)
    # monedas que caen
    for k in range(5):
        p = ease_out(prog(lt, 0.3 + k * 0.12, 0.4))
        if p > 0:
            x = 330 + k * 105
            y = lerp(380, 700 - k * 0.0, p)
            circle(d, x, y, 60, fill=Y, outline=(200, 160, 0), width=8)
            text_c(d, x, y - 3, "$", "Black", 60, K, bg=Y)
    pop_line(d, lt, 0.9, 540, 900, "LES PAGABAN", 130, C)
    pop_line(d, lt, 1.1, 540, 1040, "POR ACERTAR", 130, Y)
    stamp(d, lt, 1.8, 540, 1260, 400, 100, "Y NO SIRVIÓ", fill=R, ink=C, size=120)
    slide_line(d, lt, 2.4, 540, 1420, "se llama EFECTO ANCLA", 50, C, kind="Bold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 300, "OJO CON EL", 130, C)
    slide_line(d, lt, 0.25, 540, 440, "PRECIO TACHADO", 140, Y)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        rrect(d, 540 - 300 * e, 560, 540 + 300 * e, 800, 30, fill=K2)
        if e > 0.7:
            text_c(d, 400, 680, "$ 900", "A", 90, G, bg=K2)
            text_c(d, 690, 680, "$ 500", "A", 110, Y, bg=K2)
            p = ease_out(prog(lt, 0.9, 0.25))
            if p > 0:
                d.line([S(310), S(690), S(lerp(310, 490, p)), S(lerp(690, 660, p))], fill=R, width=S(12))
    slide_line(d, lt, 1.2, 540, 900, "ese primer número también es un ancla", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.4, 540, 965, "decidí cuánto vale para vos antes de mirarlo", 44, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.9, 540, 1130, 640, "¿TE PASÓ? SÍ O NO", fill=Y, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "whoosh"); ev(0.5, "thump"); ev(0.15, "pop", -0.3); ev(0.4, "pop"); ev(0.65, "pop", 0.3); ev(1.5, "tap")
ev(4.05, "tap"); ev(4.25, "tap"); ev(4.1, "pop")
for k in range(16): ev(4.3 + 2.0 * (1 - (1 - k / 16) ** 0.5), "tick", 0.3 if k % 2 else -0.3)
ev(6.35, "stamp"); ev(6.8, "pop", 0.4)
ev(8.05, "tap"); ev(8.3, "pop"); ev(8.55, "tap"); ev(8.75, "tap"); ev(8.95, "pop"); ev(9.4, "shimmer"); ev(10.0, "tap")
ev(12.05, "tap"); ev(12.5, "pop", -0.4)
for k in range(6): ev(12.7 + k * 0.13, "tick", -0.2)
ev(13.4, "pop", -0.4)
for k in range(8): ev(13.6 + k * 0.11, "tick", 0.2)
ev(14.4, "tap"); ev(14.6, "tap")
ev(16.05, "tap")
for k in range(5): ev(16.6 + k * 0.12, "ding", -0.4 + k * 0.2)
ev(16.9, "pop"); ev(17.1, "pop"); ev(17.8, "stamp"); ev(18.4, "tap")
ev(20.05, "tap"); ev(20.25, "pop"); ev(20.5, "pop"); ev(20.9, "swipe"); ev(21.2, "tap"); ev(21.4, "tap"); ev(21.9, "click")

if __name__ == "__main__":
    main(BEATS_EP)
