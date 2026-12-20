"""Short 2026-12-20 20:00 — Chicos y pantallas: ¿tu hijo sabe cuándo le están vendiendo algo?

Fuente: American Psychological Association (APA), Task Force on Advertising and Children, comunicado
"Television Advertising Leads to Unhealthy Habits in Children; Says APA Task Force", 23/02/2004:
el chico promedio ve más de 40.000 anuncios de TV por año; los menores de 8 años no pueden entender
críticamente los anuncios ni reconocer su intención persuasiva, y tienden a aceptarlos como verdaderos,
precisos y sin sesgo; el grupo recomienda restringir la publicidad dirigida a chicos de 8 años o menos.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Asociación Americana de Psicología (APA), 2004"


def tv(d, cx, cy, w, h, screen=K2, outline=C, t=0.0):
    """Tele genérica con antenas y patas."""
    d.line([S(cx), S(cy - h / 2), S(cx - w * 0.22), S(cy - h / 2 - h * 0.3)], fill=outline, width=S(8))
    d.line([S(cx), S(cy - h / 2), S(cx + w * 0.22), S(cy - h / 2 - h * 0.3)], fill=outline, width=S(8))
    circle(d, cx, cy - h / 2, 14, fill=outline)
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w * 0.08, fill=K2, outline=outline, width=10)
    rrect(d, cx - w / 2 + 30, cy - h / 2 + 30, cx + w / 2 - 30, cy + h / 2 - 30, w * 0.05, fill=screen)
    d.line([S(cx - w * 0.3), S(cy + h / 2), S(cx - w * 0.36), S(cy + h / 2 + 40)], fill=outline, width=S(10))
    d.line([S(cx + w * 0.3), S(cy + h / 2), S(cx + w * 0.36), S(cy + h / 2 + 40)], fill=outline, width=S(10))


def gift(d, cx, cy, s, col=R, ribbon=Y):
    rrect(d, cx - s / 2, cy - s * 0.3, cx + s / 2, cy + s / 2, s * 0.05, fill=col)
    rrect(d, cx - s * 0.56, cy - s * 0.45, cx + s * 0.56, cy - s * 0.25, s * 0.04, fill=col)
    d.rectangle([S(cx - s * 0.08), S(cy - s * 0.45), S(cx + s * 0.08), S(cy + s / 2)], fill=ribbon)
    circle(d, cx - s * 0.16, cy - s * 0.52, s * 0.12, outline=ribbon, width=int(max(4, s * 0.05)))
    circle(d, cx + s * 0.16, cy - s * 0.52, s * 0.12, outline=ribbon, width=int(max(4, s * 0.05)))


def b1(d, t):
    pop_line(d, t, 0.0, 540, 300, "¿TU HIJO SABE", 140, C)
    pop_line(d, t, 0.2, 540, 450, "CUÁNDO LE ESTÁN", 130, C)
    pop_line(d, t, 0.4, 540, 600, "VENDIENDO ALGO?", 140, Y)
    e = back(prog(t, 0.6, 0.4))
    if e > 0.02:
        flash = 0.5 + 0.5 * math.sin(t * 8)
        tv(d, 540, 1060, 560 * e, 380 * e, screen=mix(K2, (60, 50, 10), flash))
        if e > 0.9:
            g = back(prog(t, 1.2, 0.35))
            if g > 0.02: gift(d, 540, 1070, 170 * g)
    slide_line(d, t, 1.9, 540, 1400, "la respuesta te va a sorprender", 50, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "UN CHICO VE", 120, C)
    slide_line(d, lt, 0.25, 540, 420, "MÁS DE", 100, C)
    n = int(40000 * ease_out(prog(lt, 0.4, 1.4)))
    if lt > 0.4:
        sx, sy = shake(lt, 1.8, 0.3, 14)
        text_c(d, 540 + sx, 610 + sy, fmt_num(n), "A", 240, Y)
    pop_line(d, lt, 1.9, 540, 800, "ANUNCIOS POR AÑO", 110, C)
    # grilla de mini teles que se llenan
    for k in range(18):
        p = prog(lt, 0.5 + k * 0.07, 0.25)
        if p <= 0: continue
        e = back(p)
        cx = 190 + (k % 6) * 140
        cy = 1000 + (k // 6) * 120
        rrect(d, cx - 52 * e, cy - 38 * e, cx + 52 * e, cy + 38 * e, 12, fill=Y if k % 4 else R)
    slide_line(d, lt, 2.3, 540, 1420, "solo en la tele (y eso era en 2004)", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1490, FUENTE, 34, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "ANTES DE LOS", 120, C)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        circle(d, 540, 560, 170 * e, fill=Y)
        text_c(d, 540, 560, "8", "A", 250, K, scale=e, bg=Y)
    slide_line(d, lt, 0.6, 540, 800, "AÑOS", 110, C)
    # 8 velitas que se prenden una por una
    for k in range(8):
        p = prog(lt, 0.8 + k * 0.12, 0.2)
        x = 225 + k * 90
        rrect(d, x - 18, 930, x + 18, 1040, 8, fill=C if p > 0 else K2)
        if p > 0:
            fl = 1 + 0.15 * math.sin(lt * 14 + k)
            circle(d, x, 905, 16 * back(p) * fl, fill=Y)
    pop_line(d, lt, 2.0, 540, 1180, "NO SE DA CUENTA", 120, C)
    pop_line(d, lt, 2.25, 540, 1320, "QUE LE QUIEREN VENDER", 104, Y)
    slide_line(d, lt, 2.7, 540, 1450, "no reconoce la intención del anuncio", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.85, 540, 1515, FUENTE, 34, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 300, "Y CREE QUE", 130, C)
    slide_line(d, lt, 0.25, 540, 440, "EL ANUNCIO", 130, C)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        bubble(d, 540, 760, 420 * e, C, ink=C)
    # tilde verde gigante
    p = prog(lt, 1.2, 0.4)
    if p > 0:
        a = (390, 790); b = (500, 900); c = (720, 640)
        q = ease_out(p)
        if q < 0.4:
            m = (lerp(a[0], b[0], q / 0.4), lerp(a[1], b[1], q / 0.4))
            d.line([S(a[0]), S(a[1]), S(m[0]), S(m[1])], fill=GREEN, width=S(46))
        else:
            r = (q - 0.4) / 0.6
            m = (lerp(b[0], c[0], r), lerp(b[1], c[1], r))
            d.line([S(a[0]), S(a[1]), S(b[0]), S(b[1]), S(m[0]), S(m[1])], fill=GREEN, width=S(46), joint="curve")
    stamp(d, lt, 2.0, 540, 1140, 380, 100, "DICE LA VERDAD", fill=Y, ink=K, size=110)
    slide_line(d, lt, 2.5, 540, 1320, "lo toma como cierto y sin trampa", 46, C, kind="SemiBold", dy=25)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "POR ESO LOS", 110, C)
    slide_line(d, lt, 0.25, 540, 410, "PSICÓLOGOS PIDEN", 110, C)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        tv(d, 540, 770, 420 * e, 290 * e)
        ban(d, 540, 760, 250 * e, ease_out(prog(lt, 1.0, 0.4)), width=30)
    pop_line(d, lt, 1.6, 540, 1110, "LIMITAR LOS ANUNCIOS", 110, Y)
    pill(d, lt, 2.1, 540, 1260, 700, "PARA CHICOS DE 8 O MENOS", fill=R, ink=C, size=42, h=100)
    slide_line(d, lt, 2.6, 540, 1380, FUENTE, 34, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 450, "MIRÁ LOS ANUNCIOS", 104, Y)
    slide_line(d, lt, 0.45, 540, 580, "CON ÉL", 130, Y)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        person(d, 410, 870, 300 * e, C)
        person(d, 640, 920, 200 * e, Y)
    slide_line(d, lt, 1.2, 540, 1130, "y preguntale:", 48, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.4, 540, 1250, "\"¿QUÉ TE QUIEREN VENDER?\"", 90, C)
    slide_line(d, lt, 1.9, 540, 1380, "ideal antes de la carta de Navidad", 46, G, kind="SemiBold", dy=25)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.4, "thump"); ev(0.6, "pop"); ev(1.2, "ding"); ev(1.3, "shimmer"); ev(1.9, "tap")
ev(4.1, "tap", -0.3); ev(4.25, "tap", 0.3)
for k in range(12): ev(4.45 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(5.8, "thump"); ev(5.9, "pop"); ev(6.3, "tap"); ev(6.5, "tap", 0.2)
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.6, "tap")
for k in range(8): ev(8.8 + k * 0.12, "click", 0.3 if k % 2 else -0.3)
ev(10.0, "pop", -0.2); ev(10.25, "thump"); ev(10.7, "tap"); ev(10.85, "tap", 0.2)
ev(12.1, "tap", -0.2); ev(12.25, "tap", 0.2); ev(12.5, "pop"); ev(13.2, "swipe"); ev(13.85, "stamp"); ev(14.0, "thump"); ev(14.5, "tap")
ev(16.1, "tap", -0.2); ev(16.25, "tap", 0.2); ev(16.4, "pop"); ev(17.0, "swipe"); ev(17.6, "thump"); ev(18.1, "pop"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.6, "shimmer"); ev(21.2, "tap"); ev(21.4, "thump"); ev(21.9, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
