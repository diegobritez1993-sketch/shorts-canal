"""Short 2026-12-06 15:00 — Cómo te enganchan las apps.
¿Por qué las redes son gratis? Meta 2025: US$ 200.970 M de ingresos, ~97,6% publicidad,
3.580 M de personas por día (dic. 2025), anuncios mostrados +18% en el 4.º trimestre.
Fuente: Meta, resultados 4.º trimestre y año 2025 (comunicado y prepared remarks, ene. 2026).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Fuente: Meta, resultados 2025"

def price_tag(d, cx, cy, s, col, txt, ink=K, ang=0.0):
    """Etiqueta de precio con agujerito."""
    w, h = s, s * 0.55
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30, fill=col)
    d.polygon([(S(cx - w / 2 + 2), S(cy - h / 2)), (S(cx - w / 2 - h * 0.45), S(cy)), (S(cx - w / 2 + 2), S(cy + h / 2))], fill=col)
    circle(d, cx - w / 2 - h * 0.12, cy, h * 0.1, fill=K)
    text_c(d, cx + h * 0.05, cy, txt, "A", int(h * 0.62), ink, bg=col)

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        price_tag(d, 560, 560, 420 * e, Y, "GRATIS")
    pop_line(d, t, 0.0, 540, 990, "¿POR QUÉ LAS REDES", 120, C)
    pop_line(d, t, 0.3, 540, 1130, "SON GRATIS?", 160, Y)
    stamp(d, t, 1.8, 540, 1390, 400, 90, "EL PRODUCTO SOS VOS", fill=R, ink=C, size=78)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "META GANÓ EN 2025", 110, C)
    slide_line(d, lt, 0.3, 540, 400, "dueña de Facebook, Instagram y WhatsApp", 40, C, kind="SemiBold", dy=25)
    p = ease_out(prog(lt, 0.6, 1.6))
    if lt > 0.6:
        n = 200970 * p
        text_c(d, 540, 720, "US$", "A", 110, G)
        text_c(d, 540, 880, fmt_num(n), "A", 230, Y)
        text_c(d, 540, 1080, "MILLONES", "A", 120, C, alpha=clamp((lt - 0.8) * 3))
    # monedas que caen
    for k in range(9):
        tt = lt - 0.6 - k * 0.15
        if tt > 0:
            y = 1200 + min(tt, 0.8) * 180
            x = 220 + k * 80
            circle(d, x, y, 34, fill=Y)
            text_c(d, x, y, "$", "Black", 40, K, bg=Y)
    pop_line(d, lt, 2.6, 540, 1560, "Y VOS NO LE PAGASTE NADA", 80, C)
    slide_line(d, lt, 2.8, 540, 1680, SRC + " (US$ 200.970 M)", 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "¿DE DÓNDE SALE", 120, C)
    slide_line(d, lt, 0.3, 540, 430, "TANTA PLATA?", 140, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        fr = 0.976 * ease_in_out(prog(lt, 0.8, 1.4))
        donut(d, 540, 850, 280 * e, fr, f"{int(round(fr * 100))}%", col=Y)
    pill(d, lt, 2.2, 540, 1230, 640, "DE PUBLICIDAD", fill=Y, ink=K, size=56, h=110)
    slide_line(d, lt, 2.5, 540, 1370, "98 de cada 100 dólares vienen de anuncios", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1440, SRC + " (97,6%)", 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "CADA DÍA LAS USAN", 110, C)
    # grilla de personitas que se llena
    cols, rows = 8, 5
    n_on = int(cols * rows * ease_in_out(prog(lt, 0.4, 1.4)))
    for i in range(cols * rows):
        r_, c_ = divmod(i, cols)
        x = 540 - (cols - 1) * 55 + c_ * 110
        y = 500 + r_ * 125
        person(d, x, y, 100, Y if i < n_on else (45, 45, 45))
    sx, sy = shake(lt, 2.0, 0.35, 16)
    pop_line(d, lt, 1.9, 540 + sx, 1240 + sy, "3.580 MILLONES", 170, Y, dur=0.28)
    slide_line(d, lt, 2.3, 540, 1370, "de personas (diciembre 2025)", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1450, "≈ US$ 56 por persona al año (ingresos ÷ usuarios)", 36, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1510, SRC, 34, G, kind="SemiBold", dy=20)

def ad_card(d, x0, y, w, h, ad):
    rrect(d, x0, y, x0 + w, y + h, 22, fill=(60, 52, 20) if ad else K2)
    if ad:
        rrect(d, x0 + 20, y + 20, x0 + 190, y + 66, 20, fill=Y)
        text_c(d, x0 + 105, y + 43, "ANUNCIO", "Black", 26, K, bg=Y)
        rrect(d, x0 + 20, y + 84, x0 + w - 20, y + h - 20, 14, fill=(90, 80, 30))
    else:
        circle(d, x0 + 55, y + 50, 28, fill=(70, 70, 70))
        rrect(d, x0 + 100, y + 35, x0 + w - 60, y + 62, 12, fill=(70, 70, 70))
        rrect(d, x0 + 20, y + 95, x0 + w - 20, y + h - 20, 14, fill=(50, 50, 50))

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "MÁS TIEMPO MIRANDO", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "= MÁS ANUNCIOS", 140, Y)
    # celu con feed que scrollea
    px0, py0, pw, ph = 330, 540, 420, 760
    rrect(d, px0, py0, px0 + pw, py0 + ph, 60, fill=K2, outline=C, width=8)
    off = (ease_in_out(prog(lt, 0.5, 2.6)) * 1300)
    ch = 190
    for k in range(9):
        y = py0 + 40 + k * (ch + 20) - off
        if py0 + 20 < y < py0 + ph - ch - 20:
            ad_card(d, px0 + 25, y, pw - 50, ch, k % 2 == 1)
    stamp(d, lt, 2.1, 540, 1440, 250, 85, "+18%", fill=R, ink=C, size=120)
    slide_line(d, lt, 2.4, 540, 1580, "más anuncios mostrados (fin de 2025 vs. 2024)", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1640, SRC, 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 360, "LO QUE VENDEN", 130, C)
    slide_line(d, lt, 0.3, 540, 510, "ES TU TIEMPO", 160, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        clock(d, 540, 830, 170 * e, ease_in_out(prog(lt, 0.7, 1.2)), turns=2, fill_deg=300)
    slide_line(d, lt, 1.2, 540, 1080, "ponele un límite diario a tus apps", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.7, 540, 1250, "¿CUÁNTO LES", 120, C)
    pop_line(d, lt, 1.9, 540, 1385, "DISTE HOY?", 140, Y)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop"); ev(0.05, "shimmer"); ev(0.3, "pop", 0.3); ev(1.6, "whoosh"); ev(1.8, "stamp")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3)
for k in range(12): ev(4.6 + k * 0.13, "tick", 0.3 if k % 2 else -0.3)
for k in range(9): ev(4.9 + k * 0.15, "click", -0.4 + k * 0.1)
ev(6.6, "pop"); ev(6.8, "tap")
ev(8.1, "tap"); ev(8.3, "pop")
for k in range(10): ev(8.8 + k * 0.14, "tick", 0.3 if k % 2 else -0.3)
ev(10.2, "thump"); ev(10.5, "tap"); ev(10.7, "tap")
ev(12.1, "tap")
for k in range(10): ev(12.4 + k * 0.14, "pop", -0.4 + k * 0.08)
ev(13.9, "thump"); ev(14.3, "tap"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.3, "pop")
ev(16.6, "swipe", 0.2); ev(17.4, "swipe", -0.2); ev(18.0, "swipe", 0.2)
ev(17.9, "whoosh"); ev(18.1, "stamp"); ev(18.4, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "pop")
for k in range(8): ev(20.7 + k * 0.15, "tick", 0.3 if k % 2 else -0.3)
ev(21.2, "tap"); ev(21.7, "pop", -0.2); ev(21.9, "ding", 0.2)

if __name__ == "__main__":
    main(BEATS_EP)
