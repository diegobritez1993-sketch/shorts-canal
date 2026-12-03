"""Short 2026-12-03 15:00 — Curiosidades y hábitos: el bostezo se contagia.
Fuentes: Provine, "Yawning", American Scientist 93 (2005): video de bostezos 5 min → 55% bostezó vs 21% mirando sonrisas;
leer sobre bostezos 5 min → 30% vs 11% leyendo sobre el hipo; caras con la boca tapada igual de contagiosas.
Helt et al., Univ. de Connecticut, Child Development 2010 (comunicado UConn Today sep. 2010): 120 chicos de 1 a 6 años;
1 año 0 de 20, 2 años 1 de 20 (5%), 4 años 7 de 20 (35%), 5-6 años 8 de 20 (40%); "salto" a los 4 años.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def face(d, cx, cy, r, yawn, col=Y, ink=K, cover=0.0):
    """Carita que bosteza: yawn 0..1 abre la boca y cierra los ojos."""
    circle(d, cx, cy, r, fill=col)
    ey = cy - r * 0.22
    for sx in (-1, 1):
        ex = cx + sx * r * 0.36
        if yawn > 0.35:
            d.arc([S(ex - r * 0.16), S(ey - r * 0.12), S(ex + r * 0.16), S(ey + r * 0.12)], 200, 340, fill=ink, width=int(S(max(3, r * 0.07))))
        else:
            circle(d, ex, ey, r * 0.09, fill=ink)
        # cejas que suben con el bostezo
        by = ey - r * (0.2 + 0.08 * yawn)
        d.line([S(ex - r * 0.15), S(by - sx * r * 0.05 * yawn), S(ex + r * 0.15), S(by + sx * r * 0.05 * yawn)], fill=ink, width=int(S(max(3, r * 0.06))))
    mh = r * (0.07 + 0.42 * yawn)
    mw = r * (0.32 - 0.06 * yawn)
    my = cy + r * 0.4
    d.ellipse([S(cx - mw), S(my - mh), S(cx + mw), S(my + mh)], fill=ink)
    if yawn > 0.4:
        d.ellipse([S(cx - mw * 0.55), S(my + mh * 0.25), S(cx + mw * 0.55), S(my + mh * 0.9)], fill=(200, 70, 70))
    if cover > 0:
        w = r * 0.62 * cover
        rrect(d, cx - w, my - r * 0.52, cx + w, my + r * 0.52, r * 0.08, fill=K2, outline=C, width=4)

def yawn_wave(t, t0, period=2.4):
    """0..1..0 en un ciclo de bostezo."""
    x = (t - t0) / period
    if x <= 0 or x >= 1: return 0.0
    return math.sin(math.pi * x) ** 1.5

def book(d, cx, cy, w, h, p):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, fill=C)
    d.line([S(cx), S(cy - h / 2 + 10), S(cx), S(cy + h / 2 - 10)], fill=(180, 180, 180), width=S(4))
    for side in (-1, 1):
        for k in range(6):
            lw = (w / 2 - 60) * (0.6 + 0.4 * ((k * 7 + side) % 3) / 2)
            q = clamp(p * 6 - k * 0.6 - (0 if side < 0 else 3))
            x0 = cx + (-w / 2 + 30 if side < 0 else 30)
            y = cy - h / 2 + 45 + k * (h - 90) / 5
            if q > 0:
                d.line([S(x0), S(y), S(x0 + lw * q), S(y)], fill=(120, 120, 120), width=S(10))

def b1(d, t):
    # gancho: carita gigante bostezando desde el cuadro 1
    pop_line(d, t, 0.0, 540, 260, "¿YA BOSTEZASTE?", 135, Y, dur=0.2)
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        face(d, 540, 720, 300 * e, yawn_wave(t, 0.4, 2.6))
    pop_line(d, t, 1.4, 540, 1180, "ESTE VIDEO", 120, C)
    pop_line(d, t, 1.6, 540, 1320, "TE VA A HACER BOSTEZAR", 100, Y)
    slide_line(d, t, 2.3, 540, 1450, "y la ciencia sabe por qué cuesta frenarlo", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 250, "VIERON UN VIDEO", 110, C)
    slide_line(d, lt, 0.3, 540, 370, "DE GENTE BOSTEZANDO", 100, Y)
    slide_line(d, lt, 0.45, 540, 460, "durante 5 minutos", 46, C, kind="SemiBold", dy=25)
    # grilla de 20 caritas: 11 bostezan (55%)
    yawners = {0, 2, 3, 6, 8, 9, 11, 12, 15, 17, 18}
    for r_ in range(4):
        for c_ in range(5):
            k = r_ * 5 + c_
            p = back(prog(lt, 0.5 + k * 0.03, 0.3))
            if p <= 0.02: continue
            yw = yawn_wave(lt, 1.3 + (k % 5) * 0.12, 2.0) if k in yawners else 0.0
            face(d, 220 + c_ * 160, 590 + r_ * 170, 65 * p, yw, col=Y if k in yawners else (110, 110, 110))
    pop_line(d, lt, 1.6, 540, 1330, "55% BOSTEZÓ", 150, Y, dur=0.25)
    slide_line(d, lt, 2.2, 540, 1460, "mirando sonrisas, solo 21%", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1530, "Robert Provine, American Scientist 2005", 30, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "Y NI HACE FALTA VERLO", 105, C)
    p = ease_out(prog(lt, 0.3, 1.2))
    if lt > 0.25:
        book(d, 540, 560, 640, 360, p)
    pop_line(d, lt, 0.9, 540, 860, "CON LEERLO ALCANZA", 110, Y)
    bars = [("LEYENDO SOBRE BOSTEZOS", 0.30, Y), ("LEYENDO SOBRE EL HIPO", 0.11, C)]
    for i, (lab, v, col) in enumerate(bars):
        y = 1030 + i * 190
        slide_line(d, lt, 1.2 + i * 0.3, 540, y, lab, 42, col, kind="Bold", dy=20)
        q = ease_out(prog(lt, 1.4 + i * 0.3, 0.7))
        if q > 0:
            rrect(d, 120, y + 40, 120 + 700 * v / 0.30 * q, y + 110, 20, fill=col)
            text_l(d, 140 + 700 * v / 0.30 * q, y + 75, f"{int(round(v * 100 * q))}%", "A", 70, col)
    slide_line(d, lt, 2.3, 540, 1460, "bostezaron durante 5 minutos de lectura", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1530, "Provine, American Scientist 2005", 30, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "¿Y SI TAPÁS LA BOCA?", 115, C)
    e = back(prog(lt, 0.3, 0.4))
    cov = ease_out(prog(lt, 1.0, 0.35))
    if e > 0.02:
        face(d, 540, 700, 280 * e, 0.85 if lt > 0.3 else 0.0, cover=cov)
    sx, sy = shake(lt, 1.7, 0.3, 14)
    stamp(d, lt, 1.6, 540 + sx, 1180 + sy, 430, 100, "IGUAL CONTAGIA", fill=R, ink=C, size=110)
    slide_line(d, lt, 2.2, 540, 1360, "caras con la boca tapada contagiaron igual", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.35, 540, 1420, "lo que contagia es la cara entera", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1500, "Provine, American Scientist 2005", 30, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "LOS BEBÉS NO SE CONTAGIAN", 95, C)
    slide_line(d, lt, 0.3, 540, 350, "bostezan desde la panza, pero no por imitar", 40, C, kind="SemiBold", dy=25)
    # barras por edad (chicos que se contagiaron)
    data = [("1 AÑO", 0.0), ("2 AÑOS", 0.05), ("4 AÑOS", 0.35), ("5-6 AÑOS", 0.40)]
    base, top = 1130, 520
    for i, (lab, v) in enumerate(data):
        x = 210 + i * 220
        q = ease_out(prog(lt, 0.5 + i * 0.3, 0.6))
        h = (base - top) * v / 0.40 * q
        col = Y if v >= 0.35 else C
        if h > 1:
            rrect(d, x - 75, base - h, x + 75, base, 16, fill=col)
        if q > 0:
            text_c(d, x, base - h - 50, f"{int(round(v * 100 * q))}%", "A", 70, col)
        slide_line(d, lt, 0.4 + i * 0.3, x, base + 50, lab, 40, C, kind="Bold", dy=20)
    d.line([S(100), S(base), S(980), S(base)], fill=G, width=S(4))
    pop_line(d, lt, 1.9, 540, 1300, "EL SALTO: A LOS 4 AÑOS", 105, Y)
    slide_line(d, lt, 2.3, 540, 1420, "120 chicos de 1 a 6 años · Helt et al., Univ. de Connecticut, 2010", 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "NO LO PODÉS EVITAR:", 120, C)
    slide_line(d, lt, 0.3, 540, 430, "TU CEREBRO COPIA", 120, Y)
    slide_line(d, lt, 0.5, 540, 540, "y nadie sabe del todo para qué sirve", 44, C, kind="SemiBold", dy=25)
    for i, x in enumerate((360, 720)):
        e = back(prog(lt, 0.6 + i * 0.2, 0.3))
        if e > 0.02:
            face(d, x, 760, 120 * e, yawn_wave(lt, 0.9 + i * 0.5, 1.8))
    pop_line(d, lt, 1.7, 540, 1010, "¿BOSTEZASTE", 130, C)
    pop_line(d, lt, 1.9, 540, 1150, "MIENTRAS LO MIRABAS?", 110, Y)
    pill(d, lt, 2.3, 540, 1310, 560, "COMENTÁ: SÍ O NO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop"); ev(0.8, "shimmer"); ev(1.4, "pop", -0.2); ev(1.6, "pop", 0.2); ev(2.3, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3); ev(4.45, "tap")
for k in range(20): ev(4.5 + k * 0.03, "click", -0.5 + (k % 5) * 0.25)
ev(5.3, "shimmer"); ev(5.6, "thump"); ev(6.2, "tap"); ev(6.4, "tap", 0.3)
ev(8.1, "tap"); ev(8.3, "rustle"); ev(8.9, "pop")
ev(9.2, "tap", -0.3)
for k in range(6): ev(9.4 + k * 0.1, "tick", -0.3)
ev(9.5, "tap", 0.3)
for k in range(4): ev(9.7 + k * 0.1, "tick", 0.3)
ev(10.3, "tap"); ev(10.5, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(13.0, "swipe"); ev(13.4, "stamp"); ev(13.6, "thump"); ev(14.2, "tap"); ev(14.35, "tap")
ev(16.1, "tap"); ev(16.3, "tap")
for i in range(4):
    ev(16.4 + i * 0.3, "tap", -0.4 + i * 0.27)
    for k in range(4): ev(16.5 + i * 0.3 + k * 0.1, "tick", -0.4 + i * 0.27)
ev(17.9, "thump"); ev(18.3, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "tap"); ev(20.6, "pop", -0.3); ev(20.8, "pop", 0.3)
ev(21.7, "pop", -0.2); ev(21.9, "pop", 0.2); ev(22.3, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
