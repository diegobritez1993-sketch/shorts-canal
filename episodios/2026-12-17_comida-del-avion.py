"""Short 2026-12-17 15:00 — ¿Por qué la comida del avión no tiene gusto?
Pilar: Curiosidades y hábitos.
Fuentes: Fraunhofer IBP para Lufthansa ("A feast for research", 2010-2011): en cabina simulada la sal se
percibe 20-30% menos intensa y lo dulce 15-20% menos; ácidos y aromas frutales más estables.
Yan y Dando, Cornell, J. Exp. Psychol.: Human Perception and Performance 2015: con ~85 dB (ruido de avión)
se apaga lo dulce y se potencia el umami; Lufthansa notó que se tomaba tanto jugo de tomate como cerveza.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SKY = (18, 30, 58)

def plane(d, cx, cy, s, col=C, rot=0.0):
    """Avión visto desde arriba (apunta hacia arriba), rotado rot radianes."""
    pts_list = [
        [(0, -0.5), (0.07, -0.42), (0.07, 0.38), (0, 0.46), (-0.07, 0.38), (-0.07, -0.42)],      # fuselaje
        [(0.06, -0.08), (0.5, 0.12), (0.5, 0.2), (0.06, 0.08), (-0.06, 0.08), (-0.5, 0.2), (-0.5, 0.12), (-0.06, -0.08)],  # alas
        [(0.05, 0.3), (0.2, 0.42), (0.2, 0.47), (0, 0.42), (-0.2, 0.47), (-0.2, 0.42), (-0.05, 0.3)],  # cola
    ]
    ca, sa = math.cos(rot), math.sin(rot)
    for pts in pts_list:
        d.polygon([(S(cx + (x * ca - y * sa) * s), S(cy + (x * sa + y * ca) * s)) for x, y in pts], fill=col)

def tray(d, cx, cy, w, e):
    """Bandeja de comida de avión."""
    w = w * e
    rrect(d, cx - w / 2, cy - w * 0.32, cx + w / 2, cy + w * 0.32, 26 * e, fill=(60, 60, 64))
    rrect(d, cx - w * 0.45, cy - w * 0.26, cx + w * 0.05, cy + w * 0.26, 18 * e, fill=(230, 226, 214))
    circle(d, cx - w * 0.2, cy, w * 0.17, fill=(196, 150, 90))
    rrect(d, cx + w * 0.1, cy - w * 0.26, cx + w * 0.45, cy - w * 0.02, 14 * e, fill=(120, 170, 90))
    circle(d, cx + w * 0.27, cy + w * 0.14, w * 0.1, fill=(200, 60, 50))

def shaker(d, cx, cy, s, col=C, dots=K):
    """Salero."""
    rrect(d, cx - s * 0.28, cy - s * 0.2, cx + s * 0.28, cy + s * 0.5, s * 0.1, fill=col)
    d.pieslice([S(cx - s * 0.28), S(cy - s * 0.48), S(cx + s * 0.28), S(cy + 0.04 * s)], 180, 360, fill=col)
    for dx, dy in ((-0.1, -0.3), (0.1, -0.3), (0, -0.38), (0, -0.22)):
        circle(d, cx + dx * s, cy + dy * s, s * 0.035, fill=dots)

def b1(d, t):
    d.rectangle([0, 0, S(1080), S(1920)], fill=K)
    e = back(prog(t, 0.0, 0.45))
    if e > 0.02:
        tray(d, 540, 560, 640, e)
        # signo de pregunta flotando
        text_c(d, 830 + 10 * math.sin(t * 3), 330, "?", "A", 200 * e, Y)
    pop_line(d, t, 0.0, 540, 980, "¿POR QUÉ LA COMIDA", 118, C)
    pop_line(d, t, 0.25, 540, 1125, "DEL AVIÓN", 160, Y)
    pop_line(d, t, 0.6, 540, 1290, "NO TIENE GUSTO?", 140, C)
    slide_line(d, t, 1.6, 540, 1440, "no es (solo) culpa del cocinero", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    bgc = SKY
    d.rectangle([0, 0, S(1080), S(1920)], fill=bgc)
    # nubes pasando
    for k in range(5):
        x = (k * 260 - lt * 220) % 1400 - 160
        y = 760 + (k % 3) * 170
        for dx, r in ((0, 50), (55, 65), (115, 48)):
            circle(d, x + dx, y, r, fill=(40, 56, 92))
    e = back(prog(lt, 0.2, 0.4))
    if e > 0.02:
        plane(d, 540, 900 + 12 * math.sin(lt * 4), 420 * e, C, rot=math.radians(90))
    slide_line(d, lt, 0.1, 540, 300, "LUFTHANSA ENCARGÓ", 105, C, bg=bgc)
    slide_line(d, lt, 0.3, 540, 425, "UN ESTUDIO", 130, Y, bg=bgc)
    slide_line(d, lt, 0.6, 540, 530, "en una cabina de avión simulada", 46, C, kind="SemiBold", dy=25, bg=bgc)
    pill(d, lt, 1.6, 540, 1250, 640, "AIRE SECO", fill=Y, ink=K, size=48, h=100)
    pill(d, lt, 2.1, 540, 1380, 640, "PRESIÓN BAJA", fill=Y, ink=K, size=48, h=100)
    slide_line(d, lt, 2.6, 540, 1500, "como a 10.000 metros de altura", 44, C, kind="SemiBold", dy=20, bg=bgc)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "LA SAL SE SIENTE", 120, C)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        shaker(d, 300, 750, 330 * e)
    # barra de intensidad que baja de 100% a 70%
    p = ease_in_out(prog(lt, 0.9, 1.2))
    x0, x1, y0, y1 = 520, 940, 560, 940
    if lt > 0.5:
        rrect(d, x0, y0, x1, y1, 30, outline=C, width=8)
        lvl = 1 - 0.30 * p
        top = y1 - 20 - (y1 - y0 - 40) * lvl
        rrect(d, x0 + 20, top, x1 - 20, y1 - 20, 20, fill=mix(Y, R, p))
        text_c(d, (x0 + x1) / 2, y0 - 40, f"{int(round(100 * lvl))}%", "Black", 48, C)
    for k in range(int(p * 6)):
        circle(d, 300 + (k % 3 - 1) * 40, 960 + k * 18, 7, fill=C)
    sx, sy = shake(lt, 2.2, 0.35, 16)
    pop_line(d, lt, 2.0, 540 + sx, 1150 + sy, "HASTA 30% MENOS", 125, R, dur=0.28)
    slide_line(d, lt, 2.5, 540, 1290, "aunque tenga la misma sal", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1360, "Fraunhofer IBP para Lufthansa", 36, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "Y LO DULCE", 130, C)
    pop_line(d, lt, 0.3, 540, 440, "HASTA 20% MENOS", 140, Y)
    # 5 terrones de azúcar: uno se esfuma
    fade = ease_in_out(prog(lt, 1.2, 0.9))
    for k in range(5):
        e = back(prog(lt, 0.5 + k * 0.1, 0.35))
        if e <= 0.02: continue
        cx = 220 + k * 160
        s = 120 * e
        col = C if k != 2 else mix(C, K, fade)
        oy = -fade * 80 if k == 2 else 0
        rrect(d, cx - s / 2, 800 - s / 2 + oy, cx + s / 2, 800 + s / 2 + oy, 16, fill=col)
        if k != 2 or fade < 0.9:
            rrect(d, cx - s / 2 + 14, 800 - s / 2 + 14 + oy, cx + s / 2 - 14, 800 - s / 2 + 34 + oy, 8,
                  fill=mix(col, (210, 205, 195), 0.6))
    slide_line(d, lt, 2.2, 540, 1040, "lo ácido y lo frutal casi no cambian", 44, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.6, 540, 1180, 620, "MENOS SABOR", fill=R, ink=C, size=46, h=100)
    slide_line(d, lt, 2.9, 540, 1300, "Fraunhofer IBP para Lufthansa", 36, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "Y EL RUIDO", 130, C)
    slide_line(d, lt, 0.3, 540, 420, "TAMBIÉN TE ENGAÑA", 110, Y)
    # ondas de sonido saliendo de un parlante
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        cx, cy = 300, 760
        d.rectangle([S(cx - 60 * e), S(cy - 50 * e), S(cx), S(cy + 50 * e)], fill=C)
        d.polygon([(S(cx - 10), S(cy - 50 * e)), (S(cx + 90 * e), S(cy - 120 * e)), (S(cx + 90 * e), S(cy + 120 * e)), (S(cx - 10), S(cy + 50 * e))], fill=C)
        for k in range(3):
            ph = (lt * 1.5 + k / 3) % 1
            r = 120 + ph * 110
            d.arc([S(cx - r + 100), S(cy - r), S(cx + r + 100), S(cy + r)], -40, 40, fill=mix(K, Y, 1 - ph), width=S(14))
    pop_line(d, lt, 0.9, 820, 760, "85 dB", 140, Y)
    pill(d, lt, 1.6, 540, 1030, 700, "APAGA LO DULCE", fill=R, ink=C, size=46, h=100)
    pill(d, lt, 2.0, 540, 1160, 700, "SUBE LO UMAMI", fill=GREEN, ink=K, size=46, h=100)
    slide_line(d, lt, 2.4, 540, 1270, "como el del tomate: por eso se pide tanto", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.5, 540, 1330, "jugo de tomate arriba del avión", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1410, "Yan y Dando, Univ. Cornell, 2015", 36, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    e = ease_in_out(prog(lt, 0.0, 3.0))
    plane(d, lerp(-150, 1230, e), lerp(980, 900, e), 200, Y, rot=math.radians(80))
    slide_line(d, lt, 0.1, 540, 380, "NO ES TU", 150, C)
    pop_line(d, lt, 0.3, 540, 540, "IMAGINACIÓN", 160, Y)
    pop_line(d, lt, 1.3, 540, 1200, "¿Y VOS QUÉ PEDÍS", 115, C)
    pop_line(d, lt, 1.5, 540, 1335, "EN EL AVIÓN?", 115, Y)
    slide_line(d, lt, 2.0, 540, 1460, "contame en los comentarios", 46, C, kind="SemiBold", dy=25)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.1, "shimmer"); ev(0.25, "thump"); ev(0.6, "pop", 0.3); ev(1.6, "tap")
ev(4.1, "tap", -0.3); ev(4.2, "whoosh", 0.4); ev(4.3, "pop", 0.3); ev(4.6, "tap"); ev(5.6, "pop", -0.3); ev(6.1, "pop", 0.3); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "pop", -0.3)
for k in range(10): ev(8.9 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
for k in range(6): ev(9.2 + k * 0.15, "rustle", -0.3)
ev(10.0, "stamp"); ev(10.5, "tap"); ev(10.7, "tap", 0.2)
ev(12.1, "tap"); ev(12.3, "thump")
for k in range(5): ev(12.5 + k * 0.1, "pop", -0.4 + k * 0.2)
ev(13.3, "swipe", 0.5); ev(14.2, "tap"); ev(14.6, "pop"); ev(14.9, "tap")
ev(16.1, "tap"); ev(16.3, "pop", 0.2); ev(16.4, "buzz", -0.3); ev(16.9, "thump", 0.3)
ev(17.6, "pop", -0.2); ev(18.0, "ding", 0.2); ev(18.4, "tap"); ev(18.7, "tap")
ev(20.0, "whoosh", -0.6); ev(20.1, "tap"); ev(20.3, "thump"); ev(21.3, "pop", -0.2); ev(21.5, "pop", 0.2); ev(22.0, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
