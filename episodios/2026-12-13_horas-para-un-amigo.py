"""Short 2026-12-13 20:00 — Mente y emociones: ¿cuántas horas hacen falta para hacerte amigo de alguien?
Fuente: Jeffrey A. Hall, Univ. de Kansas, Journal of Social and Personal Relationships 2018 (comunicado KU 06/03/2018).
355 adultos recién mudados (encuesta online) + 112 universitarios de primer año; ~50 h de conocido a amigo casual
(40-60), ~90 h a amigo (80-100), más de 200 h a amigo cercano; cuenta el tiempo de charla, bromas, jugar; trabajar juntos suma menos.
Hall: "no podés obligar a nadie a pasar tiempo con vos, pero sí podés invitarlo".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def hourglass(d, cx, cy, w, h, p, col=Y):
    """Reloj de arena; p 0..1 = arena que ya cayó."""
    top = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx, cy)]
    bot = [(cx - w / 2, cy + h / 2), (cx + w / 2, cy + h / 2), (cx, cy)]
    for tri in (top, bot):
        d.polygon([(S(x), S(y)) for x, y in tri], fill=K2, outline=C)
    # arena arriba (triángulo que se achica hacia el centro)
    q = 1 - p
    if q > 0.01:
        yy = cy - h / 2 * q
        hw = w / 2 * q * 0.92
        d.polygon([(S(cx - hw), S(yy)), (S(cx + hw), S(yy)), (S(cx), S(cy - 4))], fill=col)
    if p > 0.01:
        yy = cy + h / 2 - h / 2 * p * 0.9
        hw = w / 2 * (1 - p * 0.9) * 0.95
        d.polygon([(S(cx - w / 2 * 0.95), S(cy + h / 2 - 4)), (S(cx + w / 2 * 0.95), S(cy + h / 2 - 4)), (S(cx + hw), S(yy)), (S(cx - hw), S(yy))], fill=col)
        if p < 0.98:
            d.line([S(cx), S(cy), S(cx), S(cy + h / 2 - 6)], fill=col, width=S(6))
    rrect(d, cx - w / 2 - 30, cy - h / 2 - 30, cx + w / 2 + 30, cy - h / 2, 12, fill=C)
    rrect(d, cx - w / 2 - 30, cy + h / 2, cx + w / 2 + 30, cy + h / 2 + 30, 12, fill=C)

def b1(d, t):
    e = ease_out(prog(t, 0.0, 0.9))
    person(d, lerp(120, 380, e), 520, 260, C)
    person(d, lerp(960, 700, e), 520, 260, Y)
    if e > 0.95:
        hb = back(prog(t, 0.9, 0.3))
        if hb > 0.02: heart(d, 540, 400, 110 * hb, R)
    pop_line(d, t, 0.3, 540, 900, "¿CUÁNTAS HORAS", 150, C)
    pop_line(d, t, 0.6, 540, 1050, "HACEN FALTA PARA", 100, C)
    pop_line(d, t, 0.85, 540, 1210, "UN AMIGO?", 190, Y)
    slide_line(d, t, 1.6, 540, 1370, "la ciencia lo calculó", 50, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "UN ESTUDIO SIGUIÓ A", 110, C)
    for cx, n, l1, l2, t0 in [(290, 355, "adultos que", "se mudaron", 0.4), (790, 112, "universitarios", "recién llegados", 0.9)]:
        p = ease_out(prog(lt, t0, 1.0))
        if p > 0:
            circle(d, cx, 620, 190 * back(prog(lt, t0, 0.35)), fill=K2, outline=Y if cx < 500 else C, width=8)
            text_c(d, cx, 620, str(int(round(n * p))), "A", 140, Y if cx < 500 else C)
            slide_line(d, lt, t0 + 0.3, cx, 870, l1, 44, C, kind="SemiBold", dy=20)
            slide_line(d, lt, t0 + 0.4, cx, 925, l2, 44, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.9, 540, 1130, "Y CONTARON LAS HORAS", 100, C)
    pop_line(d, lt, 2.2, 540, 1250, "QUE PASARON JUNTOS", 100, Y)
    slide_line(d, lt, 2.6, 540, 1370, "Jeffrey Hall, Univ. de Kansas, 2018", 36, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 270, "DE CONOCIDO", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "A AMIGO CASUAL", 120, Y)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        hourglass(d, 540, 760, 300 * e, 440 * e, ease_in_out(prog(lt, 0.7, 1.6)))
    stamp(d, lt, 2.2, 540, 1170, 330, 110, "~50 HORAS", fill=Y, ink=K, size=150)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "PARA SER", 120, C)
    slide_line(d, lt, 0.3, 540, 410, "AMIGO DE VERDAD", 130, Y)
    # escalera
    steps = [(160, 1050), (420, 900), (680, 750)]
    for k, (x, y) in enumerate(steps):
        p = ease_out(prog(lt, 0.4 + k * 0.15, 0.3))
        if p > 0:
            rrect(d, x, y + (1 - p) * 60, x + 250, 1110, 14, fill=mix(K, K2 if k < 2 else (60, 60, 60), p), outline=C if k == 1 else None, width=6)
    cl = ease_in_out(prog(lt, 1.0, 1.0))
    px = lerp(285, 545, cl); py = lerp(1050, 900, cl) - 150 - math.sin(cl * math.pi) * 60
    person(d, px, py, 200, Y)
    n = int(round(lerp(50, 90, ease_out(prog(lt, 1.0, 1.4)))))
    sx, sy = shake(lt, 2.4, 0.3, 14)
    text_c(d, 540 + sx, 1290 + sy, f"~{n} HORAS", "A", 180, Y if n >= 90 else C)
    slide_line(d, lt, 2.6, 540, 1430, "de casual a amigo", 46, C, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "Y AMIGO", 120, C)
    slide_line(d, lt, 0.3, 540, 390, "DEL ALMA", 150, Y)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        lvl = ease_in_out(prog(lt, 0.7, 1.2))
        heart(d, 540, 680, 330 * e, K2)
        # relleno: dibujar corazón rojo recortado por nivel
        if lvl > 0:
            heart(d, 540, 680, 330 * e * (0.35 + 0.65 * lvl), mix(K2, R, lvl))
    pop_line(d, lt, 1.7, 540, 980, "MÁS DE 200 HORAS", 140, R)
    slide_line(d, lt, 2.2, 540, 1110, "suman charlas, risas y juegos", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.35, 540, 1170, "trabajar juntos suma menos", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1260, "Hall, J. of Social and Personal Relationships, 2018", 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 380, "NADIE TE OBLIGA,", 120, C)
    slide_line(d, lt, 0.3, 540, 530, "PERO INVITALO VOS", 130, Y)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        bubble(d, 540, 790, 260 * e, C)
    slide_line(d, lt, 1.2, 540, 1010, "un mate, un partido, una caminata", 44, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.7, 540, 1170, 700, "¿A QUIÉN INVITÁS HOY?", fill=Y, ink=K, size=46, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "swipe", -0.5); ev(0.05, "swipe", 0.5); ev(0.3, "pop", -0.3); ev(0.6, "pop", 0.3); ev(0.85, "thump"); ev(0.95, "ding"); ev(1.6, "tap")
ev(4.1, "tap"); ev(4.4, "pop", -0.4)
for k in range(8): ev(4.5 + k * 0.12, "tick", -0.4)
ev(4.9, "pop", 0.4)
for k in range(8): ev(5.0 + k * 0.12, "tick", 0.4)
ev(5.9, "pop"); ev(6.2, "pop"); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "tap"); ev(8.7, "rustle"); ev(9.6, "rustle"); ev(10.0, "stamp")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(3): ev(12.4 + k * 0.15, "click")
for k in range(10): ev(13.0 + k * 0.14, "tick", 0.3 if k % 2 else -0.3)
ev(14.4, "thump"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.7, "shimmer"); ev(17.7, "thump"); ev(18.2, "tap"); ev(18.35, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "pop"); ev(21.2, "tap"); ev(21.7, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
