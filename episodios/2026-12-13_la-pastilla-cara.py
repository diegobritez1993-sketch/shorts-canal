"""Short 2026-12-13 15:00 — Curiosidades y hábitos: ¿la pastilla cara te cura más? (placebo y precio)
Fuente: Waber, Shiv, Carmon y Ariely, JAMA 299(9), 05/03/2008 (comunicado Duke Today, mar. 2008).
82 personas; misma pastilla placebo presentada como calmante nuevo; US$ 2,50 por dosis vs. rebajada a 10 centavos;
85% vs. 61% dijeron sentir menos dolor ante descargas eléctricas leves en la muñeca.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

BLUE = (90, 140, 255)

def capsule(d, cx, cy, w, h, ang=0.0, split=0.0, c1=R, c2=C):
    """Cápsula de dos colores; split 0..1 la abre en dos mitades."""
    half = w / 2
    off = split * w * 0.35
    for side, col in ((-1, c1), (1, c2)):
        x = cx + side * (half / 2 + off)
        y = cy - split * h * 0.6 * (1 if side < 0 else -0.3)
        rrect(d, x - half / 2 - (h / 2 if side < 0 else 0), y - h / 2, x + half / 2 + (h / 2 if side > 0 else 0), y + h / 2, h / 2 if True else 0, fill=col)
    if split < 0.05:
        d.line([S(cx), S(cy - h / 2), S(cx), S(cy + h / 2)], fill=K, width=S(6))

def tag(d, cx, cy, w, h, txt, fill=Y, ink=K, size=80, rot_sway=0.0):
    """Etiqueta de precio con agujero."""
    sx = rot_sway
    pts = [(cx - w / 2 + sx, cy - h / 2), (cx + w / 2 - h * 0.35 + sx, cy - h / 2), (cx + w / 2 + sx, cy),
           (cx + w / 2 - h * 0.35 + sx, cy + h / 2), (cx - w / 2 + sx, cy + h / 2)]
    d.polygon([(S(x), S(y)) for x, y in pts], fill=fill)
    circle(d, cx + w / 2 - h * 0.38 + sx, cy, h * 0.1, fill=K)
    text_c(d, cx - h * 0.3 + sx, cy, txt, "A", size, ink, bg=fill)

def bolt(d, cx, cy, s, col):
    pts = [(0, -1), (-0.45, 0.1), (-0.05, 0.1), (-0.25, 1), (0.45, -0.15), (0.05, -0.15), (0.25, -1)]
    d.polygon([(S(cx + x * s * 0.5), S(cy + y * s * 0.5)) for x, y in pts], fill=col)

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        for k in range(5, 0, -1):
            circle(d, 540, 500, 90 + k * 38 * e, fill=mix(K, R, 0.04 * (6 - k) * e))
        capsule(d, 540, 500, 380 * e, 150 * e)
    pt = back(prog(t, 0.9, 0.4))
    if pt > 0.02:
        tag(d, 760, 330 + math.sin(t * 4) * 8, 260 * pt, 110 * pt, "US$", size=int(70 * pt))
    pop_line(d, t, 0.3, 540, 880, "¿LA PASTILLA", 150, C)
    pop_line(d, t, 0.55, 540, 1060, "CARA", 200, Y)
    pop_line(d, t, 0.8, 540, 1240, "TE CURA MÁS?", 150, C)
    slide_line(d, t, 1.6, 540, 1390, "mirá este experimento", 50, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "82 PERSONAS", 150, Y)
    slide_line(d, lt, 0.35, 540, 410, "probaron un calmante \"nuevo\"", 48, C, kind="SemiBold", dy=25)
    # brazo + descargas
    e = ease_out(prog(lt, 0.4, 0.5))
    if e > 0:
        x1 = lerp(-50, 700, e)
        rrect(d, -60, 760, x1, 900, 60, fill=(200, 160, 130))
        rrect(d, x1 - 200, 745, x1 - 120, 915, 16, fill=K2, outline=C, width=6)
        for k, (bx, by) in enumerate([(760, 700), (860, 830), (770, 960)]):
            fl = (math.sin(lt * 22 + k * 2) > -0.2) and lt > 1.0
            if fl: bolt(d, bx, by, 150, Y)
    pop_line(d, lt, 1.6, 540, 1140, "DESCARGAS LEVES", 120, C)
    slide_line(d, lt, 1.9, 540, 1260, "en la muñeca, para medir el dolor", 46, C, kind="SemiBold", dy=25)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "EL SECRETO:", 140, C)
    sp = ease_in_out(prog(lt, 0.6, 0.7))
    e = back(prog(lt, 0.2, 0.35))
    if e > 0.02:
        capsule(d, 540, 650, 420 * e, 170 * e, split=sp)
    if sp > 0.6:
        slide_line(d, lt, 1.2, 540, 680, "vacía", 60, G, kind="Bold", dy=20)
    stamp(d, lt, 1.6, 540, 1000, 380, 110, "ERA PLACEBO", fill=R, ink=C, size=140)
    slide_line(d, lt, 2.2, 540, 1200, "una pastilla sin ningún remedio", 48, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "LA MISMA PASTILLA", 120, C)
    slide_line(d, lt, 0.3, 540, 410, "DOS PRECIOS", 140, Y)
    pl = ease_out(prog(lt, 0.6, 0.45)); pr = ease_out(prog(lt, 1.3, 0.45))
    if pl > 0:
        tag(d, lerp(-300, 330, pl), 700 + math.sin(lt * 3) * 6, 420, 160, "US$ 2,50", size=88)
        slide_line(d, lt, 0.9, 330, 830, "precio normal", 44, C, kind="SemiBold", dy=20)
    if pr > 0:
        tag(d, lerp(1400, 760, pr), 1000 + math.sin(lt * 3 + 1) * 6, 420, 160, "10 ¢", fill=(70, 70, 70), ink=C, size=100)
        slide_line(d, lt, 1.6, 760, 1130, "\"rebajada\"", 44, C, kind="SemiBold", dy=20)
    pill(d, lt, 2.4, 540, 1330, 680, "ADENTRO, LO MISMO: NADA", fill=Y, ink=K, size=42, h=100)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "SINTIERON", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "MENOS DOLOR", 150, Y)
    base = 1180
    for i, (cx, pct, col, lab, t0) in enumerate([(330, 85, Y, "LA CARA", 0.6), (750, 61, G, "LA BARATA", 0.6)]):
        p = ease_out(prog(lt, t0, 1.3))
        if lt > t0 - 0.1:
            rrect(d, cx - 120, base - 600, cx + 120, base, 24, fill=K2)
            hgt = 600 * pct / 100 * p
            if hgt > 30:
                rrect(d, cx - 120, base - hgt, cx + 120, base, 24, fill=col)
            text_c(d, cx, base - hgt - 70, f"{int(round(pct * p))}%", "A", 120, C)
            text_c(d, cx, base + 60, lab, "Black", 44, col)
    sx, sy = shake(lt, 2.0, 0.35, 14)
    pop_line(d, lt, 2.0, 540 + sx, 1370 + sy, "¡CON LA MISMA PASTILLA!", 90, R)
    slide_line(d, lt, 2.4, 540, 1480, "Waber, Shiv, Carmon y Ariely, JAMA 2008", 36, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 380, "TU CEREBRO", 140, C)
    slide_line(d, lt, 0.3, 540, 540, "CREE EN EL PRECIO", 130, Y)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        tag(d, 540, 790, 380 * e, 150 * e, "$$$", size=int(100 * e))
        if lt > 1.0:
            p = ease_out(prog(lt, 1.0, 0.3))
            d.line([S(330), S(700), S(lerp(330, 750, p)), S(lerp(700, 880, p))], fill=R, width=S(18))
    slide_line(d, lt, 1.4, 540, 1020, "el genérico trae el mismo principio activo", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.6, 540, 1080, "ante la duda, preguntá en la farmacia", 42, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.0, 540, 1230, 640, "¿TE PASÓ? SÍ O NO", fill=Y, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.3, "pop", -0.3); ev(0.55, "thump"); ev(0.8, "pop", 0.3); ev(0.9, "ding", 0.4); ev(1.6, "tap")
ev(4.1, "tap"); ev(4.35, "tap", 0.2); ev(4.5, "swipe", -0.4)
for k in range(6): ev(5.0 + k * 0.33, "buzz", 0.4)
ev(5.6, "pop"); ev(5.9, "tap")
ev(8.1, "tap"); ev(8.2, "pop"); ev(8.6, "rustle"); ev(9.4, "stamp"); ev(10.2, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(12.6, "swipe", -0.5); ev(12.9, "tap", -0.3); ev(13.3, "swipe", 0.5); ev(13.6, "tap", 0.3); ev(14.4, "click")
ev(16.1, "tap"); ev(16.3, "pop")
for k in range(10): ev(16.6 + k * 0.13, "tick", 0.35 if k % 2 else -0.35)
ev(18.0, "thump"); ev(18.4, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "pop"); ev(21.0, "swipe"); ev(21.4, "tap"); ev(21.6, "tap"); ev(22.0, "click")

if __name__ == "__main__":
    main(BEATS_EP)
