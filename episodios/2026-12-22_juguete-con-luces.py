"""Short 2026-12-22 20:00 — Chicos y pantallas: ¿le regalás un juguete con luces y sonidos? Con eso se charla menos.

Fuente: Sosa, "Association of the Type of Toy Used During Play With the Quantity and Quality of Parent-Infant
Communication", JAMA Pediatrics 2016 (Northern Arizona Univ.; comunicado vía ScienceDaily 23/12/2015; Neuroscience News):
- 26 parejas padre/madre-bebé, bebés de 10 a 16 meses, juego en casa grabado en audio.
- juguetes electrónicos (laptop de bebé, granja que habla, celu de bebé) vs tradicionales (rompecabezas de madera,
  encastre, bloques) vs 5 libros de cartón.
- palabras del adulto por minuto: 39,6 electrónicos · 55,6 tradicionales · 66,9 libros.
- con electrónicos: menos turnos de conversación, menos respuestas del adulto; el bebé vocalizó 2,9/min vs 3,9 con libros.
- estudio chico (26 familias); conclusión de los autores: desalentar los juguetes electrónicos "educativos".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Sosa, JAMA Pediatrics, 2016"
BLUE = (70, 120, 230)
WOOD = (196, 140, 80)
PINK = (240, 110, 150)


def toy_laptop(d, cx, cy, s, t=0.0, flash=True):
    """Laptop de juguete con botones que titilan."""
    if s < 6: return
    d.polygon([(S(cx - s * .45), S(cy - s * .05)), (S(cx + s * .45), S(cy - s * .05)), (S(cx + s * .38), S(cy - s * .6)), (S(cx - s * .38), S(cy - s * .6))], fill=PINK)
    rrect(d, cx - s * .3, cy - s * .52, cx + s * .3, cy - s * .13, s * .04, fill=(40, 40, 60))
    circle(d, cx, cy - s * .33, s * .09, fill=mix((40, 40, 60), Y, .5 + .5 * math.sin(t * 9)))
    rrect(d, cx - s * .55, cy - s * .05, cx + s * .55, cy + s * .2, s * .06, fill=mix(PINK, K, .2))
    cols = [R, Y, GREEN, BLUE]
    for k in range(4):
        on = (int(t * 6) + k) % 4 == 0 if flash else False
        circle(d, cx - s * .36 + k * s * .24, cy + s * .075, s * .075, fill=mix(cols[k], C, .55) if on else cols[k])


def blocks(d, cx, cy, s):
    if s < 6: return
    for (dx, dy, col, ch) in ((-.3, .15, R, "A"), (.3, .15, BLUE, "B"), (0, -.42, Y, "C")):
        x, y = cx + dx * s, cy + dy * s
        rrect(d, x - s * .28, y - s * .28, x + s * .28, y + s * .28, s * .05, fill=col)
        text_c(d, x, y, ch, "A", s * .38, K, bg=col)


def book(d, cx, cy, s, openp=0.0):
    if s < 6: return
    w = s * (.5 + .5 * openp)
    rrect(d, cx - w * .55, cy - s * .38, cx + w * .55, cy + s * .38, s * .05, fill=GREEN)
    if openp > .3:
        d.line([S(cx), S(cy - s * .38), S(cx), S(cy + s * .38)], fill=mix(GREEN, K, .4), width=S(6))
    heart(d, cx - (w * .27 if openp > .3 else 0), cy, s * .22, C)
    if openp > .3: circle(d, cx + w * .27, cy, s * .1, fill=Y)


def b1(d, t):
    pop_line(d, t, -0.2, 540, 270, "¿LE REGALÁS", 160, C)
    pop_line(d, t, 0.15, 540, 430, "UN JUGUETE CON", 140, C)
    pop_line(d, t, 0.35, 540, 590, "LUCES Y SONIDOS?", 150, Y)
    e = back(prog(t, 0.1, 0.4))
    jig = math.sin(t * 20) * 6 if t > 0.6 else 0
    toy_laptop(d, 540 + jig, 1160, 520 * e, t)
    # notitas musicales saliendo
    if t > 0.6:
        for k in range(4):
            q = (t * 0.8 + k / 4) % 1
            x = 540 + (k - 1.5) * 170 + 30 * math.sin(q * 6)
            y = 900 - q * 170
            col = mix(K, [Y, R, GREEN, BLUE][k], math.sin(math.pi * q))
            circle(d, x, y, 22, fill=col); d.line([S(x + 18), S(y), S(x + 18), S(y - 70)], fill=col, width=S(8))
    stamp(d, t, 2.0, 540, 1400, 430, 90, "MIRÁ ESTO ANTES", fill=Y, size=120)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 270, "26 FAMILIAS", 150, C)
    slide_line(d, lt, 0.3, 540, 400, "bebés de 10 a 16 meses, jugando en casa", 46, C, kind="SemiBold", dy=25)
    for cx, f, t0, lab, col in ((200, "lap", 0.6, "ELECTRÓNICOS", PINK), (540, "blk", 1.0, "BLOQUES", WOOD), (880, "bk", 1.4, "LIBROS", GREEN)):
        e = back(prog(lt, t0, 0.35))
        if e <= 0.02: continue
        if f == "lap": toy_laptop(d, cx, 820, 290 * e, t)
        elif f == "blk": blocks(d, cx, 790, 230 * e)
        else: book(d, cx, 780, 260 * e, openp=ease_out(prog(lt, t0 + 0.3, 0.4)))
        pill(d, lt, t0 + 0.15, cx, 1000, 310, lab, fill=col, ink=K, size=30)
    pop_line(d, lt, 2.1, 540, 1200, "¿CON CUÁL", 130, C)
    pop_line(d, lt, 2.35, 540, 1340, "SE HABLÓ MÁS?", 130, Y)
    slide_line(d, lt, 2.7, 540, 1470, FUENTE, 34, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "PALABRAS DE LOS PADRES", 104, C)
    slide_line(d, lt, 0.25, 540, 370, "por minuto, en promedio", 46, C, kind="SemiBold", dy=25)
    base, top = 1150, 520
    vals = ((220, 39.6, PINK, "ELECTRÓNICOS"), (540, 55.6, WOOD, "BLOQUES"), (860, 66.9, GREEN, "LIBROS"))
    for k, (cx, v, col, lab) in enumerate(vals):
        p = ease_out(prog(lt, 0.5 + k * 0.35, 0.8))
        if p <= 0: continue
        h = (base - top) * (v / 70) * p
        rrect(d, cx - 110, base - h, cx + 110, base, 24, fill=col)
        text_c(d, cx, base - h - 60, f"{v * p:.0f}", "A", 100, C)
        text_c(d, cx, base + 55, lab, "A", 50, col)
    pop_line(d, lt, 2.2, 540, 1340, "CON LUCES: EL MÍNIMO", 110, Y)
    slide_line(d, lt, 2.6, 540, 1460, FUENTE, 34, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "Y MENOS CHARLA", 140, C)
    slide_line(d, lt, 0.25, 540, 395, "menos idas y vueltas entre los dos", 46, C, kind="SemiBold", dy=25)
    # adulto y bebé con burbujas que van y vienen
    e = back(prog(lt, 0.3, 0.35))
    if e > 0.02:
        person(d, 260, 900, 420 * e, C)
        person(d, 820, 980, 260 * e, Y)
    for k in range(5):
        q = back(prog(lt, 0.8 + k * 0.3, 0.3))
        if q <= 0.02: continue
        left = k % 2 == 0
        x = 380 if left else 700
        y = 600 + k * 30 - (k // 2) * 60
        bubble(d, x, y, 140 * q, C if left else Y)
    # bebé "hablando" menos: barras de comparación
    p = ease_out(prog(lt, 2.0, 0.6))
    if p > 0:
        text_l(d, 120, 1180, "el bebé, sonidos por minuto:", "SemiBold", 42, C)
        for k, (v, col, lab) in enumerate(((2.9, PINK, "electrónicos"), (3.9, GREEN, "libros"))):
            y = 1270 + k * 100
            rrect(d, 120, y - 32, 120 + 180 * v * p, y + 32, 32, fill=col)
            text_l(d, 140 + 180 * v * p, y, f"{v:.1f}".replace(".", ",") + "  " + lab, "Bold", 40, C)
    slide_line(d, lt, 2.8, 540, 1540, FUENTE, 34, G, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "¿POR QUÉ?", 160, C)
    pop_line(d, lt, 0.4, 540, 430, "EL JUGUETE HABLA POR VOS", 100, Y)
    e = back(prog(lt, 0.6, 0.35))
    toy_laptop(d, 540, 860, 420 * e, t)
    if lt > 1.0:
        for k in range(3):
            q = (lt * 1.2 + k / 3) % 1
            r = 260 + q * 150
            for a0, a1 in ((-35, 35), (145, 215)):
                d.arc([S(540 - r), S(760 - r), S(540 + r), S(760 + r)], a0, a1, fill=mix(K, Y, 1 - q), width=S(10))
    slide_line(d, lt, 1.6, 540, 1150, "y vos te quedás mirando", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1290, "ojo: es un estudio chico,", 44, G, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.35, 540, 1350, "pero desaconsejan los \"educativos\" con luces", 34, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 270, "ESTA NAVIDAD:", 130, Y)
    slide_line(d, lt, 0.25, 540, 410, "BLOQUES O UN LIBRO", 120, C)
    slide_line(d, lt, 0.45, 540, 540, "Y JUGÁ CON ÉL", 120, C)
    blocks(d, 330, 860, 280 * back(prog(lt, 0.7, 0.35)))
    book(d, 760, 860, 300 * back(prog(lt, 0.85, 0.35)), openp=ease_out(prog(lt, 1.1, 0.4)))
    pop_line(d, lt, 1.4, 540, 1180, "LA CHARLA", 150, Y)
    pop_line(d, lt, 1.6, 540, 1330, "ES EL MEJOR REGALO", 110, C)
    slide_line(d, lt, 2.0, 540, 1450, "mandáselo a quien tenga un bebé", 46, C, kind="SemiBold", dy=25)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump"); ev(0.15, "pop", 0.2); ev(0.35, "pop", -0.2); ev(0.6, "ding"); ev(0.9, "shimmer"); ev(1.3, "ding", 0.4); ev(1.8, "stamp")
ev(4.1, "tap"); ev(4.3, "tap", 0.2); ev(4.6, "pop", -0.6); ev(4.75, "tap", -0.6); ev(5.0, "pop"); ev(5.15, "tap"); ev(5.4, "pop", 0.6); ev(5.55, "tap", 0.6); ev(5.8, "rustle", 0.6)
ev(6.1, "pop"); ev(6.35, "thump"); ev(6.7, "tap")
ev(8.1, "tap"); ev(8.25, "tap", 0.2)
for k in range(18): ev(8.5 + k * 0.08, "tick", -0.5 + k / 18)
ev(10.2, "thump"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.25, "tap", 0.2); ev(12.3, "pop", -0.4); ev(12.35, "pop", 0.4)
for k in range(5): ev(12.8 + k * 0.3, "pop", -0.4 if k % 2 == 0 else 0.4)
ev(14.0, "swipe"); ev(14.3, "tick"); ev(14.5, "tick"); ev(14.8, "tap")
ev(16.1, "tap"); ev(16.4, "thump"); ev(16.6, "pop"); ev(17.0, "buzz"); ev(17.6, "tap"); ev(18.2, "tap", 0.2)
ev(20.05, "ding"); ev(20.25, "tap", -0.2); ev(20.45, "tap", 0.2); ev(20.7, "pop", -0.4); ev(20.85, "pop", 0.4); ev(21.1, "rustle", 0.4)
ev(21.4, "thump"); ev(21.6, "pop"); ev(22.0, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
