"""Short 2026-12-02 15:00 — Cómo te enganchan las apps: el poder de lo predeterminado.
Fuentes: Bloomberg/MacRumors 01/05/2024 (documentos del juicio antimonopolio EE.UU. vs. Google: US$ 20.000 M a Apple en 2022);
fallo del juez Amit Mehta, ago. 2024 (la mayoría no sabe que Google es el predeterminado ni que se puede cambiar);
Johnson y Goldstein, "Do Defaults Save Lives?", Science 2003 (encuesta online 161 personas: 42% opt-in vs 82% opt-out).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

MONEY = (60, 170, 90)

def bill(d, cx, cy, w, h, rot_col=MONEY):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 14, fill=rot_col, outline=(30, 110, 55), width=6)
    circle(d, cx, cy, h * 0.3, outline=(30, 110, 55), width=6)
    text_c(d, cx, cy + 2, "$", "Black", int(h * 0.4), (30, 110, 55), bg=rot_col)

def magnifier(d, cx, cy, s, col):
    circle(d, cx, cy, s * 0.32, outline=col, width=max(4, int(s * 0.09)))
    a = math.radians(45)
    x0, y0 = cx + math.cos(a) * s * 0.32, cy + math.sin(a) * s * 0.32
    d.line([S(x0), S(y0), S(x0 + s * 0.3), S(y0 + s * 0.3)], fill=col, width=S(max(5, int(s * 0.11))))

def b1(d, t):
    # gancho: cifra gigante desde el cuadro 1 + lluvia de billetes
    pop_line(d, t, 0.0, 540, 330, "US$ 20.000", 190, Y, dur=0.2)
    pop_line(d, t, 0.05, 540, 500, "MILLONES", 150, C, dur=0.2)
    for k in range(7):
        t0 = 0.4 + k * 0.18
        p = ease_out(prog(t, t0, 0.5))
        if p > 0:
            x = 220 + (k * 137) % 640
            y = lerp(620, 860 + (k % 3) * 70, p)
            bill(d, x, y, 250, 120)
    pop_line(d, t, 1.6, 540, 1200, "POR UNA OPCIÓN", 115, C)
    pop_line(d, t, 1.9, 540, 1340, "QUE VIENE DE FÁBRICA", 105, Y)
    slide_line(d, t, 2.5, 540, 1470, "¿quién paga eso? y ¿por qué?", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "GOOGLE LE PAGÓ", 120, C)
    slide_line(d, lt, 0.3, 540, 410, "A APPLE", 130, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        phone(d, 540, 800, 380 * e, 560 * e)
        if e > 0.9:
            rrect(d, 380, 610, 700, 690, 40, fill=C)
            magnifier(d, 425, 645, 60, K)
            p = prog(lt, 0.9, 0.6)
            n = int(len("buscar...") * p)
            text_l(d, 465, 650, "buscar..."[:n], "SemiBold", 34, (90, 90, 90))
            for k in range(3):
                rrect(d, 380, 730 + k * 80, 700, 780 + k * 80, 20, fill=(48, 48, 48))
    pill(d, lt, 1.5, 540, 1120, 800, "BUSCADOR PREDETERMINADO", fill=Y, ink=K, size=40, h=96)
    pop_line(d, lt, 2.0, 540, 1290, "SOLO EN 2022", 110, C)
    slide_line(d, lt, 2.3, 540, 1410, "para ser el que ya viene en Safari", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1480, "documentos del juicio antimonopolio en EE.UU. (Bloomberg, 2024)", 27, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "¿POR QUÉ TANTA PLATA?", 105, C)
    # grilla de personas: casi nadie cambia (una sola se da vuelta)
    for r in range(4):
        for c in range(6):
            k = r * 6 + c
            p = back(prog(lt, 0.3 + k * 0.03, 0.3))
            if p <= 0.02: continue
            col = Y
            if k == 15 and lt > 2.0:
                col = C
            person(d, 190 + c * 140, 520 + r * 170, 120 * p, col)
    sx, sy = shake(lt, 1.4, 0.3, 14)
    pop_line(d, lt, 1.2, 540 + sx, 1260 + sy, "CASI NADIE LO CAMBIA", 115, Y, dur=0.25)
    slide_line(d, lt, 1.8, 540, 1390, "la mayoría ni sabe cuál tiene", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.95, 540, 1450, "ni que se puede cambiar", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1530, "fallo del juez Mehta, EE.UU., 2024", 32, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "PASA HASTA CON", 100, C)
    pop_line(d, lt, 0.3, 540, 390, "DONAR ÓRGANOS", 140, Y)
    base, top = 1150, 560
    bars = [(330, 0.42, "HABÍA QUE", "MARCAR \"SÍ\"", C), (750, 0.82, "YA VENÍA", "MARCADO", Y)]
    for i, (x, v, l1, l2, col) in enumerate(bars):
        p = ease_out(prog(lt, 0.7 + i * 0.6, 0.9))
        h = (base - top) * v * p
        rrect(d, x - 120, base - h, x + 120, base, 20, fill=col)
        if p > 0:
            text_c(d, x, base - h - 60, f"{int(round(v * 100 * p))}%", "A", 100, col)
        slide_line(d, lt, 0.5, x, base + 55, l1, 50, C, kind="Bold", dy=20)
        slide_line(d, lt, 0.5, x, base + 115, l2, 50, col, kind="Bold", dy=20)
    slide_line(d, lt, 2.2, 540, 1400, "aceptaron donar: el doble con la casilla marcada", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1470, "encuesta online a 161 personas · Johnson y Goldstein, Science 2003", 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "LAS APPS LO SABEN", 120, C)
    slide_line(d, lt, 0.3, 540, 380, "lo que viene activado, casi siempre queda así", 42, C, kind="SemiBold", dy=25)
    rows = ["Autoplay", "Ubicación", "Anuncios a medida", "Notificaciones"]
    for i, lab in enumerate(rows):
        p = ease_out(prog(lt, 0.5 + i * 0.25, 0.3))
        if p > 0:
            toggle_row(d, 110 - (1 - p) * 300, 480 + i * 175, lab, 1.0)
    stamp(d, lt, 2.2, 540, 1330, 440, 95, "¿LO ELEGISTE VOS?", fill=R, ink=C, size=95)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 450, "REVISÁ LOS AJUSTES", 120, Y)
    slide_line(d, lt, 0.5, 540, 560, "de cada app nueva, apenas la instalás", 44, C, kind="SemiBold", dy=25)
    q = 1 - ease_in_out(prog(lt, 1.0, 0.4))
    if lt > 0.6:
        toggle_row(d, 110, 660, "Autoplay", q)
    pop_line(d, lt, 1.7, 540, 1010, "¿ALGUNA VEZ", 120, C)
    pop_line(d, lt, 1.9, 540, 1140, "LOS REVISASTE?", 120, Y)
    pill(d, lt, 2.3, 540, 1300, 560, "COMENTÁ: SÍ O NO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "thump")
for k in range(7): ev(0.4 + k * 0.18, "rustle", -0.4 + (k % 3) * 0.4)
ev(1.6, "pop", -0.2); ev(1.9, "pop", 0.2); ev(2.5, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "pop", 0.3); ev(4.4, "whoosh")
for k in range(9): ev(4.9 + k * 0.066, "click", 0.2 if k % 2 else -0.2)
ev(5.5, "pop"); ev(6.0, "thump"); ev(6.3, "tap"); ev(6.5, "tap", 0.3)
ev(8.1, "tap")
for k in range(24): ev(8.3 + k * 0.03, "tick", -0.5 + (k % 6) * 0.2)
ev(9.2, "stamp"); ev(9.8, "tap"); ev(10.0, "ding"); ev(10.2, "tap")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(8): ev(12.7 + k * 0.11, "tick", -0.4)
ev(13.6, "thump", -0.4)
for k in range(8): ev(13.3 + k * 0.11, "tick", 0.4)
ev(14.2, "thump", 0.4); ev(14.4, "tap")
ev(16.1, "tap"); ev(16.3, "tap")
for i in range(4): ev(16.5 + i * 0.25, "toggle", -0.3 + i * 0.2)
ev(18.0, "stamp")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "tap"); ev(21.0, "toggle"); ev(21.7, "pop", -0.2); ev(21.9, "pop", 0.2); ev(22.3, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
