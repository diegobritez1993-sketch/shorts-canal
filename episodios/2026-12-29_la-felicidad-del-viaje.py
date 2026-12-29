"""Short 2026-12-29 20:00 — Mente y emociones.
¿Sos más feliz antes del viaje? La felicidad de las vacaciones está en la espera.
Fuente: Nawijn, Marchand, Veenhoven y Vingerhoets, "Vacationers Happier, but Most not Happier After a Holiday",
Applied Research in Quality of Life 2010 (Universidad Erasmus de Róterdam; ScienceDaily 18/02/2010).
1.530 adultos de Países Bajos, 974 se fueron de vacaciones; los que esperaban un viaje eran más felices;
a la vuelta, igual que los que no viajaron; salvo un viaje muy relajado: algo más felices, sobre todo las 2 primeras
semanas; a las 8 semanas el efecto se borró del todo; sugerencia del autor: 2 o más escapadas cortas en el año.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Nawijn et al., Applied Research in Quality of Life, 2010"

def suitcase(d, cx, cy, s, col=Y, ink=K):
    """Valija: cuerpo redondeado, manija y dos franjas."""
    w, h = s, s * 0.72
    d.rounded_rectangle([S(cx - s * 0.18), S(cy - h / 2 - s * 0.16), S(cx + s * 0.18), S(cy - h / 2 + s * 0.04)], radius=S(s * 0.06), outline=col, width=int(S(s * 0.05)))
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, s * 0.09, fill=col)
    for fx in (-0.25, 0.25):
        d.rectangle([S(cx + fx * w - s * 0.035), S(cy - h / 2), S(cx + fx * w + s * 0.035), S(cy + h / 2)], fill=mix(col, ink, 0.3))
    for fx in (-0.38, 0.38):
        circle(d, cx + fx * w, cy + h / 2 + s * 0.04, s * 0.05, fill=C)

def plane(d, cx, cy, s, col=C):
    """Avioncito visto desde arriba, apuntando a la derecha."""
    d.polygon([(S(cx + s * 0.5), S(cy)), (S(cx - s * 0.45), S(cy - s * 0.06)), (S(cx - s * 0.45), S(cy + s * 0.06))], fill=col)
    d.polygon([(S(cx + s * 0.05), S(cy)), (S(cx - s * 0.15), S(cy - s * 0.42)), (S(cx - s * 0.25), S(cy - s * 0.42)), (S(cx - s * 0.12), S(cy))], fill=col)
    d.polygon([(S(cx + s * 0.05), S(cy)), (S(cx - s * 0.15), S(cy + s * 0.42)), (S(cx - s * 0.25), S(cy + s * 0.42)), (S(cx - s * 0.12), S(cy))], fill=col)
    d.polygon([(S(cx - s * 0.36), S(cy)), (S(cx - s * 0.46), S(cy - s * 0.18)), (S(cx - s * 0.52), S(cy - s * 0.18)), (S(cx - s * 0.46), S(cy))], fill=col)
    d.polygon([(S(cx - s * 0.36), S(cy)), (S(cx - s * 0.46), S(cy + s * 0.18)), (S(cx - s * 0.52), S(cy + s * 0.18)), (S(cx - s * 0.46), S(cy))], fill=col)

def face(d, cx, cy, r, smile, col=Y, ink=K):
    """Carita: smile 1 = sonrisa grande, 0 = boca recta."""
    circle(d, cx, cy, r, fill=col)
    for sx in (-0.35, 0.35):
        circle(d, cx + sx * r, cy - r * 0.2, r * 0.11, fill=ink)
    w = int(S(r * 0.1))
    if smile > 0.05:
        hh = r * 0.5 * smile
        d.arc([S(cx - r * 0.45), S(cy + r * 0.1 - hh), S(cx + r * 0.45), S(cy + r * 0.1 + hh)], 15, 165, fill=ink, width=w)
    else:
        d.line([S(cx - r * 0.38), S(cy + r * 0.32), S(cx + r * 0.38), S(cy + r * 0.32)], fill=ink, width=w)

def b1(d, t):
    bob = math.sin(t * 5) * 12
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        suitcase(d, 540, 520 + bob, 380 * e)
    px = lerp(-200, 1300, ease_in_out(prog(t, 0.3, 2.8)))
    plane(d, px, 230, 150, col=C)
    pop_line(d, t, 0.35, 540, 900, "¿SOS MÁS FELIZ", 140, C)
    pop_line(d, t, 0.7, 540, 1070, "ANTES DEL VIAJE", 140, Y)
    pop_line(d, t, 1.0, 540, 1220, "QUE DESPUÉS?", 140, C)
    slide_line(d, t, 1.9, 540, 1380, "un estudio dice que sí", 50, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "MIDIERON LA FELICIDAD DE", 82, C)
    n = 1530 * ease_out(prog(lt, 0.3, 1.2))
    if lt > 0.3:
        text_c(d, 540, 490, fmt_num(n), "A", 250, Y)
    pop_line(d, lt, 1.0, 540, 680, "ADULTOS", 130, C)
    slide_line(d, lt, 1.2, 540, 790, "de Países Bajos", 46, C, kind="SemiBold", dy=25)
    # 10 valijitas: 6 llenas (viajaron ~64%) y 4 vacías
    for k in range(10):
        p = back(prog(lt, 1.5 + k * 0.07, 0.3))
        if p > 0.02:
            row, colm = divmod(k, 5)
            x, y = 180 + colm * 180, 990 + row * 190
            if k < 6:
                suitcase(d, x, y, 120 * p, col=Y)
            else:
                rrect(d, x - 60 * p, y - 43 * p, x + 60 * p, y + 43 * p, 10, outline=(80, 80, 80), width=6)
    pill(d, lt, 2.5, 540, 1420, 880, "974 SE FUERON DE VACACIONES", fill=Y, ink=K, size=42, h=100)
    slide_line(d, lt, 2.8, 540, 1530, SRC, 32, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "LOS QUE ESPERABAN", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "UN VIAJE", 140, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        sm = ease_in_out(prog(lt, 0.8, 1.0))
        face(d, 540, 800, 190 * e, sm)
        # rayitos de ilusión
        for k in range(8):
            a = k / 8 * math.tau + lt * 0.6
            r0, r1 = 225 * e, (255 + 35 * sm) * e
            d.line([S(540 + math.cos(a) * r0), S(800 + math.sin(a) * r0), S(540 + math.cos(a) * r1), S(800 + math.sin(a) * r1)], fill=mix(K, Y, sm), width=S(14))
    pop_line(d, lt, 1.8, 540, 1170, "ERAN MÁS FELICES", 130, C)
    slide_line(d, lt, 2.3, 540, 1300, "ilusionarse con el viaje ya te alegra", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1370, SRC, 32, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "¿Y A LA VUELTA?", 140, C)
    for cx, lab, t0 in [(290, "VIAJARON", 0.4), (790, "NO VIAJARON", 0.7)]:
        e = back(prog(lt, t0, 0.4))
        if e > 0.02:
            face(d, cx, 650, 160 * e, 0.0, col=C)
        pop_line(d, lt, t0 + 0.15, cx, 870, lab, 70, C)
    p = ease_out(prog(lt, 1.4, 0.4))
    if p > 0:
        text_c(d, 540, 650, "=", "A", 200 * p, Y)
    stamp(d, lt, 2.0, 540, 1090, 260, 90, "IGUAL", fill=R, ink=C, size=130)
    slide_line(d, lt, 2.5, 540, 1260, "a la vuelta, no eran más felices", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1330, "que los que se quedaron", 46, C, kind="SemiBold", dy=25)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "SALVO UN VIAJE", 120, C)
    pop_line(d, lt, 0.3, 540, 410, "MUY RELAJADO", 140, Y)
    # línea de semanas: la energía se va apagando
    x0, x1, y = 120, 960, 900
    e = ease_out(prog(lt, 0.5, 0.4))
    if e > 0:
        d.line([S(x0), S(y), S(lerp(x0, x1, e)), S(y)], fill=(80, 80, 80), width=S(10))
        for w in range(9):
            xx = lerp(x0, x1, w / 8)
            if xx <= lerp(x0, x1, e):
                circle(d, xx, y, 12, fill=C)
                text_c(d, xx, y + 55, str(w), "Bold", 36, G)
        text_c(d, 540, y + 120, "semanas después de volver", "SemiBold", 38, G)
    p = ease_in_out(prog(lt, 0.9, 2.0))
    if p > 0:
        xh = lerp(x0, x1, p)
        lvl = 1.0 if p < 0.25 else max(0.0, 1 - (p - 0.25) / 0.75)
        hh = 220 * lvl
        rrect(d, xh - 45, y - 30 - hh - 20, xh + 45, y - 30, 20, fill=mix(R, Y, lvl))
        circle(d, xh, y - 30 - hh - 70, 38, fill=mix(R, Y, lvl))
    slide_line(d, lt, 1.3, 540, 525, "un poco más felices, sobre todo 2 semanas", 42, C, kind="SemiBold", dy=25)
    sx, sy = shake(lt, 2.9, 0.3, 14)
    pop_line(d, lt, 2.7, 540 + sx, 1170 + sy, "A LAS 8: SE BORRÓ", 120, R)
    slide_line(d, lt, 3.1, 540, 1290, SRC, 32, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 480, "VARIAS ESCAPADAS", 130, Y)
    slide_line(d, lt, 0.45, 540, 620, "CORTAS", 150, Y)
    for k in range(3):
        e = back(prog(lt, 0.8 + k * 0.15, 0.35))
        if e > 0.02:
            suitcase(d, 300 + k * 240, 870 + math.sin(lt * 5 + k) * 10, 170 * e, col=[Y, C, Y][k])
    slide_line(d, lt, 1.5, 540, 1060, "repartidas en el año, y disfrutá planearlas", 42, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.9, 540, 1200, 860, "¿YA TENÉS LA PRÓXIMA? SÍ O NO", fill=C, ink=K, size=44, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
# b1
ev(0.0, "pop"); ev(0.3, "whoosh", -0.6); ev(1.6, "swipe", 0.6); ev(0.35, "pop", -0.3); ev(0.7, "pop", 0.3); ev(1.0, "thump"); ev(1.9, "tap")
# b2
ev(4.1, "tap")
for k in range(10): ev(4.3 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(5.0, "pop"); ev(5.2, "tap")
for k in range(10): ev(5.5 + k * 0.07, "click", -0.4 + k * 0.08)
ev(6.5, "pop"); ev(6.8, "tap")
# b3
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.5, "pop"); ev(8.9, "shimmer"); ev(9.8, "pop"); ev(10.3, "tap"); ev(10.5, "tap", 0.3)
# b4
ev(12.1, "tap"); ev(12.4, "pop", -0.4); ev(12.7, "pop", 0.4); ev(13.4, "click"); ev(14.0, "stamp"); ev(14.5, "tap"); ev(14.7, "tap", 0.3)
# b5
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.5, "swipe")
for k in range(9): ev(16.6 + k * 0.05, "tick", -0.4 + k * 0.1)
ev(17.3, "pop", -0.3); ev(18.0, "rustle"); ev(18.7, "pop"); ev(18.9, "thump"); ev(19.1, "tap")
# b6
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2)
for k in range(3): ev(20.8 + k * 0.15, "pop", -0.4 + k * 0.4)
ev(21.5, "tap"); ev(21.9, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
