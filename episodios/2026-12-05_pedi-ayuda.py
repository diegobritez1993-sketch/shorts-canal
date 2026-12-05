"""Short 2026-12-05 20:00 — Mente y emociones: pedí ayuda, la gente dice que sí más de lo que creés.
Fuente: Flynn y Lake (Bohns), "If you need help, just ask: Underestimating compliance with direct requests for help",
Journal of Personality and Social Psychology 95(1), 2008 (Columbia / Stanford). Estudio 1: conseguir que 5 desconocidos
llenen un cuestionario: creían que iban a tener que pedírselo a ~20 (M = 20,5); alcanzó con ~10 (M = 10,5).
Estudio 2: que alguien te acompañe hasta el gimnasio (1 "sí"): creían 7,2 pedidos; alcanzó con 2,3.
Explicación: el que pide piensa en lo que le cuesta al otro decir que sí y no en lo incómodo que es decir que no.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def hand(d, cx, cy, s, col=Y, wave=0.0):
    """Mano levantada (pedir la palabra / pedir ayuda)."""
    ang = math.sin(wave) * 0.18
    def P(x, y):
        ca, sa = math.cos(ang), math.sin(ang)
        return (S(cx + (x * ca - y * sa) * s), S(cy + (x * sa + y * ca) * s))
    # palma
    d.polygon([P(-0.32, -0.05), P(0.32, -0.05), P(0.3, 0.42), P(-0.3, 0.42)], fill=col)
    for k, (fx, fl) in enumerate(((-0.24, 0.42), (-0.08, 0.52), (0.08, 0.5), (0.24, 0.4))):
        w = 0.07
        d.polygon([P(fx - w, -0.02), P(fx + w, -0.02), P(fx + w, -fl), P(fx - w, -fl)], fill=col)
        x, y = P(fx, -fl)
        r = S(w * s)
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    # pulgar
    d.polygon([P(-0.3, 0.05), P(-0.3, 0.3), P(-0.55, 0.0), P(-0.48, -0.08)], fill=col)
    # muñeca
    d.polygon([P(-0.22, 0.4), P(0.22, 0.4), P(0.2, 0.8), P(-0.2, 0.8)], fill=col)

def checkbox(d, cx, cy, s, on):
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.2, outline=C, width=8, fill=GREEN if on > 0 else None)
    if on > 0:
        q = on
        pts = [(cx - s * 0.25, cy), (cx - s * 0.05, cy + s * 0.2), (cx + s * 0.28, cy - s * 0.22)]
        end = (lerp(pts[1][0], pts[2][0], q), lerp(pts[1][1], pts[2][1], q))
        d.line([S(pts[0][0]), S(pts[0][1]), S(pts[1][0]), S(pts[1][1]), S(end[0]), S(end[1])], fill=C, width=S(10), joint="curve")

def scale(d, cx, cy, tilt, lt):
    """Balanza: platillo izq = 'que te digan que sí cuesta', der = 'decir que no incomoda'."""
    ang = tilt * 0.28
    L = 330
    d.polygon([(S(cx - 60), S(cy + 330)), (S(cx + 60), S(cy + 330)), (S(cx), S(cy))], fill=G)
    x0, y0 = cx - math.cos(ang) * L, cy - math.sin(ang) * L
    x1, y1 = cx + math.cos(ang) * L, cy + math.sin(ang) * L
    d.line([S(x0), S(y0), S(x1), S(y1)], fill=C, width=S(16))
    circle(d, cx, cy, 22, fill=C)
    for x, y, col, lab in ((x0, y0, C, "DECIR SÍ"), (x1, y1, R, "DECIR NO")):
        d.line([S(x), S(y), S(x), S(y + 120)], fill=C, width=S(6))
        d.pieslice([S(x - 120), S(y + 60), S(x + 120), S(y + 180)], 0, 180, fill=col)
        text_c(d, x, y + 220, lab, "Black", 38, col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 280, "¿TE CUESTA", 150, C, dur=0.2)
    pop_line(d, t, 0.1, 540, 430, "PEDIR AYUDA?", 150, Y, dur=0.2)
    e = back(prog(t, 0.2, 0.4))
    if e > 0.02:
        hand(d, 540, 820, 380 * e, wave=t * 5)
    pop_line(d, t, 1.6, 540, 1230, "TU CEREBRO TE MIENTE", 110, C)
    slide_line(d, t, 2.3, 540, 1360, "te dice que la gente va a decir que no", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 240, "EL EXPERIMENTO:", 105, C)
    slide_line(d, lt, 0.3, 540, 375, "CONSEGUIR 5 \"SÍ\"", 115, Y)
    slide_line(d, lt, 0.5, 540, 485, "que 5 desconocidos llenen una encuesta", 44, C, kind="SemiBold", dy=25)
    for k in range(5):
        x = 180 + k * 180
        p = back(prog(lt, 0.7 + k * 0.1, 0.3))
        if p > 0.02:
            checkbox(d, x, 700, 120 * p, ease_out(prog(lt, 1.8 + k * 0.2, 0.2)))
    pop_line(d, lt, 1.4, 540, 960, "¿A CUÁNTOS", 120, C)
    pop_line(d, lt, 1.6, 540, 1090, "HAY QUE PEDIRLE?", 115, Y)
    slide_line(d, lt, 2.6, 540, 1220, "Flynn y Lake, Journal of Personality and Social Psychology, 2008", 26, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 250, "CREÍAN: 20 PERSONAS", 104, C)
    # 20 siluetas; la mitad se apaga
    for k in range(20):
        r_, c_ = divmod(k, 5)
        x, y = 220 + c_ * 160, 450 + r_ * 170
        p = back(prog(lt, 0.3 + k * 0.03, 0.25))
        if p <= 0.02: continue
        fade = ease_out(prog(lt, 1.5 + (19 - k) * 0.03, 0.3)) if k >= 10 else 0.0
        if k < 10:
            col = mix(C, Y, ease_out(prog(lt, 1.5, 0.3)))
        else:
            col = mix(C, (50, 50, 50), fade)
        person(d, x, y, 140 * p, col)
    pop_line(d, lt, 2.0, 540, 1220, "ALCANZÓ CON 10", 140, Y)
    stamp(d, lt, 2.4, 540, 1410, 300, 75, "LA MITAD", fill=R, ink=C, size=100)
    slide_line(d, lt, 2.8, 540, 1530, "Flynn y Lake, 2008 (promedios)", 30, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 250, "\"¿ME ACOMPAÑÁS", 115, C)
    slide_line(d, lt, 0.25, 540, 370, "AL GIMNASIO?\"", 115, Y)
    slide_line(d, lt, 0.45, 540, 470, "a un desconocido, un par de cuadras", 44, C, kind="SemiBold", dy=25)
    # dos contadores lado a lado
    for i, (x, lab, v, col, t0) in enumerate(((300, "CREÍAN", 7.2, C, 0.6), (780, "BASTÓ CON", 2.3, Y, 1.4))):
        q = ease_out(prog(lt, t0, 0.7))
        if q <= 0: continue
        rrect(d, x - 200, 600, x + 200, 960, 40, fill=K2, outline=col, width=6)
        text_c(d, x, 670, lab, "Black", 44, col)
        val = v * q
        txt = f"{val:.1f}".replace(".", ",") if isinstance(v, float) else str(int(round(val)))
        text_c(d, x, 795, txt, "A", 160, col)
        text_c(d, x, 925, "pedidos", "SemiBold", 38, col)
    pop_line(d, lt, 2.2, 540, 1130, "MENOS DE UN TERCIO", 110, Y)
    slide_line(d, lt, 2.6, 540, 1260, "la gente dice que sí mucho más de lo que pensás", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1330, "Flynn y Lake, 2008 (promedios)", 30, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "¿POR QUÉ FALLAMOS?", 120, C)
    tilt = ease_out(prog(lt, 0.9, 0.8))
    if lt > 0.3:
        scale(d, 540, 560, tilt, lt)
    slide_line(d, lt, 1.6, 540, 1180, "pensás en lo que le cuesta decir que sí...", 39, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.9, 540, 1245, "y te olvidás de lo incómodo que es decir que no", 39, Y, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.3, 540, 1320, "Flynn y Lake, 2008", 30, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    pop_line(d, lt, 0.1, 540, 320, "PEDILA.", 190, Y)
    slide_line(d, lt, 0.4, 540, 470, "AUNQUE TE DÉ VERGÜENZA", 95, C)
    e = back(prog(lt, 0.6, 0.35))
    if e > 0.02:
        bubble(d, 540, 720, 260 * e, C)
    slide_line(d, lt, 1.3, 540, 960, "y si lo que te pesa es algo de adentro,", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.5, 540, 1025, "contáselo a alguien de confianza", 42, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.0, 540, 1180, 720, "¿A QUIÉN LE PEDIRÍAS HOY?", fill=Y, ink=K, size=42, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.1, "pop"); ev(0.3, "shimmer"); ev(1.6, "thump"); ev(2.3, "tap")
ev(4.1, "tap"); ev(4.3, "pop"); ev(4.5, "tap")
for k in range(5): ev(4.7 + k * 0.1, "click", -0.6 + k * 0.3)
ev(5.4, "pop", -0.2); ev(5.6, "pop", 0.2)
for k in range(5): ev(5.8 + k * 0.2, "tick", -0.6 + k * 0.3)
ev(6.6, "tap")
ev(8.1, "tap")
for k in range(20): ev(8.3 + k * 0.03, "click", -0.5 + (k % 5) * 0.25)
ev(9.5, "swipe"); ev(10.0, "pop"); ev(10.2, "stamp"); ev(10.4, "thump"); ev(10.8, "tap")
ev(12.1, "tap"); ev(12.25, "tap", 0.3); ev(12.45, "tap")
ev(12.6, "pop", -0.4)
for k in range(7): ev(12.65 + k * 0.1, "tick", -0.4)
ev(13.4, "pop", 0.4)
for k in range(3): ev(13.45 + k * 0.2, "tick", 0.4)
ev(14.2, "thump"); ev(14.6, "tap"); ev(14.8, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.9, "whoosh"); ev(17.6, "thump"); ev(17.6, "tap"); ev(17.9, "tap"); ev(18.3, "tap")
ev(20.1, "stamp"); ev(20.4, "tap"); ev(20.6, "pop"); ev(21.3, "tap"); ev(21.5, "tap"); ev(22.0, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
