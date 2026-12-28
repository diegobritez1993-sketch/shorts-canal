"""Short 2026-12-28 15:00 — Cómo te enganchan las apps.
¿Compartiste tu resumen del año? Spotify Wrapped y el placer de hablar de uno mismo.
Fuentes: TechCrunch 04/12/2025 (datos de Spotify sobre Wrapped 2025);
Tamir y Mitchell, "Disclosing information about the self is intrinsically rewarding", PNAS 2012 (PMC3361411).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC1 = "Spotify vía TechCrunch, 04/12/2025 (Wrapped 2025)"
SRC2 = "Tamir y Mitchell, PNAS 2012 (Universidad de Harvard)"

def share_arrow(d, cx, cy, s, col):
    """Ícono de compartir: caja abierta con flecha hacia arriba."""
    w = int(S(s * 0.08))
    d.line([S(cx - s * 0.32), S(cy - s * 0.05), S(cx - s * 0.32), S(cy + s * 0.4), S(cx + s * 0.32), S(cy + s * 0.4), S(cx + s * 0.32), S(cy - s * 0.05)], fill=col, width=w, joint="curve")
    d.line([S(cx), S(cy + s * 0.18), S(cx), S(cy - s * 0.45)], fill=col, width=w)
    d.polygon([(S(cx - s * 0.2), S(cy - s * 0.25)), (S(cx + s * 0.2), S(cy - s * 0.25)), (S(cx), S(cy - s * 0.5))], fill=col)

def brain(d, cx, cy, s, col, ink=K):
    """Cerebro simple con lóbulos de círculos."""
    for (x, y, r) in [(-0.28, -0.12, 0.24), (-0.05, -0.26, 0.24), (0.22, -0.18, 0.24), (0.32, 0.08, 0.2), (-0.32, 0.12, 0.2), (0.0, 0.05, 0.3), (0.12, 0.22, 0.16)]:
        circle(d, cx + x * s, cy + y * s, r * s, fill=col)
    w = int(S(max(3, s * 0.025)))
    d.arc([S(cx - s * 0.3), S(cy - s * 0.3), S(cx + s * 0.05), S(cy + s * 0.05)], 200, 330, fill=ink, width=w)
    d.arc([S(cx - s * 0.05), S(cy - s * 0.15), S(cx + s * 0.35), S(cy + s * 0.2)], 160, 300, fill=ink, width=w)
    d.line([S(cx), S(cy - s * 0.45), S(cx), S(cy + s * 0.3)], fill=ink, width=w)

def coin(d, cx, cy, r, col=Y, ink=K):
    circle(d, cx, cy, r, fill=col)
    circle(d, cx, cy, r * 0.78, outline=mix(col, ink, 0.25), width=int(max(2, r * 0.08)))
    text_c(d, cx, cy + 2, "$", "A", r * 1.1, ink, bg=col)

def wrap_card(d, x, y, w, h, title, value, col, ink=K):
    rrect(d, x, y, x + w, y + h, 36, fill=col)
    text_c(d, x + w / 2, y + h * 0.32, title, "Bold", 34, ink, bg=col)
    text_c(d, x + w / 2, y + h * 0.65, value, "A", 90, ink, bg=col)

def b1(d, t):
    # tarjetas tipo "resumen" que caen en abanico
    cards = [("tu canción", "#1", Y, -0.18), ("tu año", "2025", C, 0.0), ("tu artista", "TOP", R, 0.18)]
    for i, (ti, val, col, rot) in enumerate(cards):
        p = back(prog(t, 0.05 + i * 0.12, 0.4))
        if p <= 0.02: continue
        x = 540 + (i - 1) * 330 * p
        y = 500 - (1 - p) * 400
        wrap_card(d, x - 145, y - 200, 290, 400, ti, val, col)
    pop_line(d, t, 0.6, 540, 920, "¿COMPARTISTE", 150, C)
    pop_line(d, t, 0.9, 540, 1080, "TU RESUMEN", 150, C)
    pop_line(d, t, 1.2, 540, 1240, "DEL AÑO?", 170, Y)
    slide_line(d, t, 2.0, 540, 1400, "spotify, wrapped y compañía: no es casualidad", 40, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "EN LAS PRIMERAS 24 HORAS", 90, C)
    n = 200 * ease_out(prog(lt, 0.3, 1.1))
    if lt > 0.3:
        text_c(d, 540, 560, f"{int(n)}", "A", 320, Y)
    pop_line(d, lt, 0.6, 540, 790, "MILLONES", 150, C)
    slide_line(d, lt, 1.2, 540, 920, "de personas abrieron su resumen 2025 de Spotify", 40, C, kind="SemiBold", dy=25)
    # personitas que se suman en grilla
    for k in range(18):
        p = back(prog(lt, 1.4 + k * 0.06, 0.3))
        if p <= 0.02: continue
        col_ = k % 6; row = k // 6
        person(d, 215 + col_ * 130, 1110 + row * 150, 120 * p, Y if (k % 5 == 0) else C)
    slide_line(d, lt, 2.8, 540, 1600, SRC1, 32, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    e = back(prog(lt, 0.05, 0.4))
    if e > 0.02:
        phone(d, 540, 640, 330 * e, 600 * e)
        if e > 0.6:
            share_arrow(d, 540, 640, 200, Y)
    # flechas que salen volando
    for k in range(7):
        p = prog(lt, 0.7 + k * 0.18, 0.8)
        if p <= 0 or p >= 1: continue
        a = -math.pi / 2 + (k - 3) * 0.42
        r = 200 + 520 * ease_out(p)
        x, y = 540 + math.cos(a) * r * 0.9, 640 + math.sin(a) * r * 0.55
        share_arrow(d, x, y, 90 * (1 - p * 0.4), mix(K, C, 1 - p))
    stamp(d, lt, 1.0, 540, 1110, 440, 120, "+500 MILLONES", fill=Y, ink=K, size=115)
    slide_line(d, lt, 1.7, 540, 1300, "de veces lo compartieron, en un solo día", 44, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.2, 540, 1430, 620, "41% MÁS QUE EN 2024", fill=R, ink=C, size=44, h=96)
    slide_line(d, lt, 2.8, 540, 1580, SRC1, 32, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "¿POR QUÉ LO SUBIMOS?", 108, C)
    e = back(prog(lt, 0.3, 0.45))
    glow = 0.5 + 0.5 * math.sin(lt * 7) if lt > 1.0 else 0
    if e > 0.02:
        if glow > 0:
            for k in range(3):
                circle(d, 540, 700, (220 + k * 45) * e, outline=mix(K, Y, glow * (0.6 - k * 0.18)), width=10)
        brain(d, 540, 710, 360 * e, mix(C, Y, glow * 0.7))
    pop_line(d, lt, 1.0, 540, 1030, "HABLAR DE VOS", 140, Y)
    pop_line(d, lt, 1.3, 540, 1180, "DA PLACER", 140, C)
    slide_line(d, lt, 1.9, 540, 1320, "se activa el circuito de recompensa del cerebro,", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.1, 540, 1375, "el mismo que responde a la comida o la plata", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1520, SRC2, 32, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "EN UN EXPERIMENTO,", 100, C)
    slide_line(d, lt, 0.3, 540, 400, "PERDÍAN PLATA", 130, R)
    slide_line(d, lt, 0.6, 540, 520, "con tal de responder preguntas sobre sí mismos", 40, C, kind="SemiBold", dy=20)
    # monedas que se caen de una pila
    for k in range(6):
        x = 400 + (k % 3) * 140
        y0 = 760 - (k // 3) * 60
        p = prog(lt, 1.0 + k * 0.12, 0.6) if k >= 3 else 0
        y = y0 + 1400 * p * p
        if p < 1:
            coin(d, x, y, 62)
    q = back(prog(lt, 1.2, 0.35))
    if q > 0.02:
        text_c(d, 540, 1000, "17% A 25%", "A", 170, Y, scale=q)
    slide_line(d, lt, 1.7, 540, 1150, "de lo que podían ganar", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.2, 540, 1290, "y del 30 al 40% de lo que decimos es sobre nosotros", 38, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1440, SRC2, 32, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "TU HISTORIA", 140, C)
    slide_line(d, lt, 0.35, 540, 450, "ES SU PUBLICIDAD", 130, Y)
    slide_line(d, lt, 0.65, 540, 570, "y encima la hacés gratis", 46, C, kind="SemiBold", dy=20)
    e = back(prog(lt, 0.8, 0.35))
    if e > 0.02:
        share_arrow(d, 540, 800, 220 * e, C)
    pop_line(d, lt, 1.4, 540, 1060, "¿VOS LO", 140, C)
    pop_line(d, lt, 1.65, 540, 1210, "COMPARTISTE?", 150, Y)
    pill(d, lt, 2.1, 540, 1370, 460, "SÍ O NO", fill=C, ink=K, size=50, h=100)
    slide_line(d, lt, 2.4, 540, 1500, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.05, "swipe", -0.4); ev(0.17, "swipe", 0); ev(0.29, "swipe", 0.4); ev(0.6, "pop"); ev(0.9, "pop", 0.2); ev(1.2, "thump"); ev(2.0, "tap")
ev(4.1, "tap")
for k in range(9): ev(4.3 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(4.6, "pop"); ev(5.2, "tap")
for k in range(0, 18, 3): ev(5.4 + k * 0.06, "pop", (k % 6 - 2.5) / 4)
ev(8.05, "pop"); ev(8.7, "whoosh", 0.3); ev(9.0, "stamp"); ev(9.7, "tap"); ev(10.2, "pop")
ev(12.1, "tap"); ev(12.3, "pop"); ev(13.0, "shimmer"); ev(13.0, "thump"); ev(13.3, "pop"); ev(13.9, "tap"); ev(14.1, "tap")
ev(16.1, "tap"); ev(16.3, "thump"); ev(16.6, "tap")
for k in range(3): ev(17.0 + k * 0.12, "click", (k - 1) * 0.4)
ev(17.2, "stamp"); ev(17.7, "tap"); ev(18.2, "tap")
ev(20.1, "tap"); ev(20.35, "tap"); ev(20.65, "tap"); ev(20.8, "pop"); ev(21.4, "pop"); ev(21.65, "thump"); ev(22.1, "ding"); ev(22.4, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
