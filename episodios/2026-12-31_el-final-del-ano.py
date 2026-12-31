"""Short 2026-12-31 15:00 — Curiosidades y hábitos.
¿Cómo vas a recordar tu 2026? Regla del pico y el final: 32 estudiantes (Univ. de California) pusieron la mano
en agua a 14 °C: prueba corta 60 s; prueba larga 60 s + 30 s más en los que el agua subía de a poco a ~15 °C.
22 de 32 (69%) eligieron repetir la LARGA. Casi no cuenta cuánto duró (descuido de la duración).
Fuente: Kahneman, Fredrickson, Schreiber y Redelmeier, "When more pain is preferred to less: adding a better end",
Psychological Science 4(6), 1993.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

BLUE = (90, 170, 255)
ICE = (170, 215, 255)
SRC = "Kahneman et al., Psychological Science, 1993"

def calendar(d, cx, cy, s, day, flip=0.0):
    rrect(d, cx - s / 2, cy - s * 0.55, cx + s / 2, cy + s * 0.55, s * 0.1, fill=C)
    rrect(d, cx - s / 2, cy - s * 0.55, cx + s / 2, cy - s * 0.2, s * 0.1, fill=R)
    d.rectangle([S(cx - s / 2), S(cy - s * 0.3), S(cx + s / 2), S(cy - s * 0.2)], fill=R)
    text_c(d, cx, cy - s * 0.37, "DIC", "A", s * 0.2, C, bg=R)
    text_c(d, cx, cy + s * 0.18, str(day), "A", s * 0.5, K, bg=C)
    for k in (-1, 1):
        rrect(d, cx + k * s * 0.25 - 12, cy - s * 0.65, cx + k * s * 0.25 + 12, cy - s * 0.45, 10, fill=G)
    if flip > 0:   # hoja que se va volando
        a = flip
        x = cx + a * 500; y = cy - a * 300
        w = s * (1 - a * 0.6)
        rrect(d, x - w / 2, y - w * 0.3, x + w / 2, y + w * 0.4, 20, fill=mix(C, K, a))

def b1(d, t):
    p = ease_in_out(prog(t, 0.1, 2.4))
    day = 1 + int(p * 30)
    fl = (t * 13) % 1.0 if p < 1 else 0
    calendar(d, 540, 560, 420, day, fl if t > 0.15 else 0)
    pop_line(d, t, 0.0, 540, 1060, "¿CÓMO VAS A", 150, C)
    pop_line(d, t, 0.25, 540, 1230, "RECORDAR TU 2026?", 135, Y)
    slide_line(d, t, 1.4, 540, 1380, "spoiler: no por todo lo que pasó", 46, C, kind="SemiBold", dy=25)

def bucket(d, cx, cy, w, h, level=0.7):
    d.polygon([(S(cx - w / 2), S(cy - h / 2)), (S(cx + w / 2), S(cy - h / 2)), (S(cx + w * 0.38), S(cy + h / 2)), (S(cx - w * 0.38), S(cy + h / 2))], fill=(60, 60, 64))
    wy = cy - h / 2 + h * (1 - level)
    q = (wy - (cy - h / 2)) / h
    hw = lerp(w / 2, w * 0.38, q)
    d.polygon([(S(cx - hw + 14), S(wy)), (S(cx + hw - 14), S(wy)), (S(cx + w * 0.38 - 14), S(cy + h / 2 - 14)), (S(cx - w * 0.38 + 14), S(cy + h / 2 - 14))], fill=BLUE)
    return wy

def hand(d, cx, top, bottom, col=C):
    rrect(d, cx - 70, top, cx + 70, bottom, 60, fill=col)
    for k in range(4):
        rrect(d, cx - 66 + k * 34, bottom - 60, cx - 40 + k * 34, bottom + 50, 13, fill=col)

def thermo(d, cx, cy, h, frac, label):
    rrect(d, cx - 30, cy - h / 2, cx + 30, cy + h / 2, 30, fill=K2, outline=C, width=6)
    circle(d, cx, cy + h / 2, 52, fill=ICE, outline=C, width=6)
    fy = lerp(cy + h / 2, cy - h / 2 + 30, frac)
    rrect(d, cx - 14, fy, cx + 14, cy + h / 2, 14, fill=ICE)
    text_c(d, cx, cy - h / 2 - 60, label, "A", 70, ICE)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 250, "EL EXPERIMENTO:", 120, C)
    slide_line(d, lt, 0.3, 540, 380, "MANO EN AGUA HELADA", 115, Y)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        wy = bucket(d, 470, 930, 480 * e, 440 * e)
        if e > 0.95:
            dip = ease_out(prog(lt, 0.8, 0.6))
            hand(d, 470, 450 + dip * 160, 680 + dip * 300)
            bucket_front = wy
            # el agua tapa la mano
            hw = 220
            d.polygon([(S(470 - hw + 14), S(wy)), (S(470 + hw - 14), S(wy)), (S(470 + 182 - 14), S(1150 - 14)), (S(470 - 182 + 14), S(1150 - 14))], fill=BLUE) if dip > 0.6 else None
            for k in range(3):
                bp = (lt * 0.8 + k / 3) % 1
                circle(d, 400 + k * 70, wy + 160 - bp * 140, 12 * (1 - bp) + 3, fill=ICE)
    eth = ease_out(prog(lt, 0.9, 0.4))
    if eth > 0.3: thermo(d, 860, 900, 360 * eth, 0.22, "14 °C")
    slide_line(d, lt, 1.8, 540, 1330, "32 estudiantes, Universidad de California", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1420, "a 14 °C el agua duele de verdad", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1520, SRC, 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "LO HICIERON 2 VECES", 120, C)
    x0, unit = 110, 860 / 90
    # prueba A
    pop_line(d, lt, 0.3, 200, 470, "A", 110, Y)
    pa = ease_out(prog(lt, 0.5, 0.8))
    if pa > 0:
        rrect(d, x0 + 140, 430, x0 + 140 + 60 * unit * 0.83 * pa, 520, 20, fill=BLUE)
    slide_line(d, lt, 1.1, 540, 580, "60 segundos a 14 °C", 46, C, kind="SemiBold", dy=20)
    # prueba B
    pop_line(d, lt, 1.4, 200, 800, "B", 110, Y)
    pb = ease_out(prog(lt, 1.6, 1.0))
    if pb > 0:
        L = 90 * unit * 0.83 * pb
        full = 60 * unit * 0.83
        rrect(d, x0 + 140, 760, x0 + 140 + min(L, full), 850, 20, fill=BLUE)
        if L > full:
            n = 12
            for k in range(n):
                seg0 = full + (L - full) * k / n; seg1 = full + (L - full) * (k + 1) / n
                col = mix(BLUE, (210, 230, 255), (k + 1) / n)
                d.rectangle([S(x0 + 140 + seg0 - 10), S(760), S(x0 + 140 + seg1), S(850)], fill=col)
    slide_line(d, lt, 2.3, 540, 910, "los mismos 60 s... y 30 s más,", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.5, 540, 970, "con el agua subiendo a 15 °C", 46, Y, kind="SemiBold", dy=20)
    pop_line(d, lt, 2.9, 540, 1240, "B = MÁS DOLOR EN TOTAL", 96, R)
    slide_line(d, lt, 3.1, 540, 1360, "pero termina un poco menos fría", 44, C, kind="SemiBold", dy=20)

def vote_bar(d, y, label, frac, shown, col):
    text_l(d, 110, y, label, "A", 90, C)
    rrect(d, 260, y - 50, 960, y + 50, 50, fill=K2)
    if shown > 0:
        rrect(d, 260, y - 50, 260 + max(100, 700 * frac * shown), y + 50, 50, fill=col)
        text_c(d, 260 + max(100, 700 * frac * shown) - 90, y, f"{int(round(frac * 100 * shown))}%", "A", 64, K, bg=col)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "¿CUÁL QUERÉS", 140, C)
    slide_line(d, lt, 0.3, 540, 410, "REPETIR?", 140, Y)
    s = ease_in_out(prog(lt, 0.8, 1.0))
    if lt > 0.6:
        vote_bar(d, 640, "A", 10 / 32, s, G)
        vote_bar(d, 800, "B", 22 / 32, s, Y)
    stamp(d, lt, 2.0, 540, 1100, 400, 115, "ELIGIERON LA B", fill=Y, size=130)
    slide_line(d, lt, 2.5, 540, 1300, "22 de 32: la más larga y dolorosa", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1400, SRC, 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "TU CEREBRO GUARDA", 115, C)
    slide_line(d, lt, 0.3, 540, 390, "EL PICO Y EL FINAL", 125, Y)
    # curva de una experiencia
    pts = []
    for i in range(61):
        x = 120 + i * 14
        q = i / 60
        y = 900 - 70 * math.sin(q * 9) - 330 * math.exp(-((q - 0.38) / 0.06) ** 2) - 220 * clamp((q - 0.85) / 0.15) ** 2
        pts.append((x, y))
    dr = ease_in_out(prog(lt, 0.5, 1.4))
    n = int(dr * 60)
    for i in range(n):
        q = i / 60
        dim = 0.35 if 0.48 < q < 0.85 or q < 0.28 else 1.0
        col = mix(K, C, dim)
        d.line([S(pts[i][0]), S(pts[i][1]), S(pts[i + 1][0]), S(pts[i + 1][1])], fill=col, width=S(12))
    d.line([S(110), S(1020), S(980), S(1020)], fill=G, width=S(4))
    if dr > 0.4:
        e = back(prog(lt, 1.1, 0.3))
        px, py = pts[23]
        circle(d, px, py, 30 * e, fill=R)
        pill(d, lt, 1.15, px, py - 90, 220, "PICO", fill=R, ink=C, size=40, h=76)
    if dr >= 1:
        e = back(prog(lt, 1.9, 0.3))
        px, py = pts[60]
        circle(d, px - 10, py, 30 * e, fill=Y)
        pill(d, lt, 1.95, px - 90, py - 90, 230, "FINAL", size=40, h=76)
    pop_line(d, lt, 2.3, 540, 1190, "LO DEMÁS SE DESTIÑE", 115, C)
    slide_line(d, lt, 2.6, 540, 1320, "y casi no cuenta cuánto duró", 46, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "CERRÁ TU 2026", 150, C)
    slide_line(d, lt, 0.3, 540, 480, "CON ALGO LINDO", 150, Y)
    for k in range(14):  # chispas de festejo
        p = prog(lt, 0.4 + (k % 4) * 0.12, 1.2)
        if 0 < p < 1:
            a = k / 14 * math.tau
            r = 60 + 230 * ease_out(p)
            circle(d, 540 + math.cos(a) * r, 760 + math.sin(a) * r * 0.6, 12 * (1 - p) + 3, fill=Y if k % 2 else C)
    slide_line(d, lt, 0.7, 540, 760, "un abrazo, una charla, un buen final", 44, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.5, 540, 1060, "¿CÓMO TERMINA", 125, C)
    pop_line(d, lt, 1.7, 540, 1210, "TU AÑO?", 150, Y)
    slide_line(d, lt, 2.1, 540, 1350, "contame en los comentarios", 46, C, kind="SemiBold", dy=25)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump"); ev(0.25, "pop", 0.2)
for k in range(16): ev(0.2 + k * 0.14, "rustle" if k % 3 == 0 else "tick", -0.4 if k % 2 else 0.4)
ev(1.4, "tap")
ev(4.1, "tap"); ev(4.3, "pop"); ev(4.4, "pop", -0.3)
ev(4.9, "swipe", -0.3); ev(5.3, "shimmer", -0.2); ev(5.0, "tap", 0.5)
ev(5.8, "tap"); ev(6.4, "tap"); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "pop", -0.5); ev(8.5, "swipe", 0.2); ev(9.1, "tap")
ev(9.4, "pop", -0.5); ev(9.6, "swipe", 0.2); ev(10.3, "tap"); ev(10.5, "tap")
ev(10.9, "thump"); ev(11.1, "tap")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(10): ev(12.8 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(13.85, "whoosh"); ev(14.0, "stamp"); ev(14.5, "tap"); ev(14.7, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.5, "swipe", -0.5)
ev(17.1, "ding", -0.2); ev(17.15, "pop", -0.2); ev(17.9, "ding", 0.4); ev(17.95, "pop", 0.4)
ev(18.3, "thump"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.4, "shimmer"); ev(20.7, "tap"); ev(21.5, "pop"); ev(21.7, "thump"); ev(22.1, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
