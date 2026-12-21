"""Short 2026-12-21 20:00 — Curiosidades y hábitos: ¿envolvés horrible los regalos? A tus amigos les gusta más.

Fuente: Rixom, Mas y Rixom, "Presentation Matters: The Effect of Wrapping Neatness on Gift Attitudes",
Journal of Consumer Psychology 2019 (Univ. de Nevada, Reno; The Conversation, dic. 2019):
1) 180 universitarios recibieron una taza envuelta prolija o desprolija: con envoltorio desprolijo el regalo gustó más.
2) el envoltorio prolijo sube las expectativas y el regalo no llega; el desprolijo las supera.
3) 261 adultos: con un amigo cercano gusta más el desprolijo; con un conocido, el prolijo (señal de que valora la relación).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Rixom, Mas y Rixom, J. of Consumer Psychology, 2019"
BLUE = (70, 120, 230)
ROJO2 = (190, 35, 28)


def poly(d, cx, cy, s, rot, pts, fill):
    ca, sa = math.cos(rot), math.sin(rot)
    d.polygon([(S(cx + (x * ca - y * sa) * s), S(cy + (x * sa + y * ca) * s)) for x, y in pts], fill=fill)


def neat(d, cx, cy, s, rot=0.0, col=BLUE, rib=Y):
    """Regalo impecable: caja, cinta en cruz y moño simétrico."""
    if s < 4: return
    P = lambda pts, f: poly(d, cx, cy, s, rot, pts, f)
    P([(-.5, -.38), (.5, -.38), (.5, .5), (-.5, .5)], col)
    P([(-.07, -.38), (.07, -.38), (.07, .5), (-.07, .5)], rib)
    P([(-.5, .0), (.5, .0), (.5, .13), (-.5, .13)], rib)
    P([(0, -.38), (-.34, -.62), (-.34, -.34)], rib)
    P([(0, -.38), (.34, -.62), (.34, -.34)], rib)
    ca, sa = math.cos(rot), math.sin(rot)
    circle(d, cx + .39 * sa * s, cy - .39 * ca * s, s * .08, fill=mix(rib, K, .25))


def sloppy(d, cx, cy, s, rot=0.0, col=R):
    """Regalo desastre: bordes arrugados, papel que falta, cintas adhesivas torcidas."""
    if s < 4: return
    P = lambda pts, f: poly(d, cx, cy, s, rot, pts, f)
    P([(-.52, -.30), (-.38, -.42), (-.2, -.36), (-.02, -.47), (.17, -.37), (.36, -.46), (.55, -.33), (.48, -.1), (.56, .1),
       (.47, .3), (.53, .5), (.25, .46), (.05, .54), (-.2, .47), (-.45, .53), (-.5, .28), (-.43, .08), (-.54, -.1)], col)
    P([(.12, .14), (.3, .05), (.49, .16), (.47, .3), (.52, .48), (.3, .46), (.2, .32)], (176, 132, 82))   # cartón a la vista
    P([(-.38, -.42), (-.2, -.36), (-.12, .02), (-.3, .2), (-.24, -.05)], ROJO2)                             # pliegues
    P([(.17, -.37), (.36, -.46), (.24, -.1), (.3, .02), (.14, -.12)], ROJO2)
    P([(-.45, .53), (-.2, .47), (-.1, .25), (-.28, .34)], ROJO2)
    tape = (232, 222, 180)
    P([(-.30, -.12), (.14, -.28), (.18, -.17), (-.26, -.01)], tape)
    P([(-.12, .2), (.24, .30), (.21, .41), (-.15, .31)], tape)
    P([(-.42, .1), (-.31, .08), (-.24, .38), (-.35, .40)], tape)


def mug(d, cx, cy, s, col=C):
    d.arc([S(cx + s * .18), S(cy - s * .22), S(cx + s * .66), S(cy + s * .24)], -95, 95, fill=col, width=int(max(1, S(s * .09))))
    rrect(d, cx - s * .4, cy - s * .42, cx + s * .4, cy + s * .45, s * .1, fill=col)
    heart(d, cx, cy + s * .02, s * .42, R)


def b1(d, t):
    pop_line(d, t, -0.2, 540, 290, "¿ENVOLVÉS", 170, C)
    pop_line(d, t, 0.15, 540, 465, "HORRIBLE", 200, Y)
    pop_line(d, t, 0.35, 540, 635, "LOS REGALOS?", 150, C)
    e = back(prog(t, -0.1, 0.4))
    sloppy(d, 540, 980, 480 * e, rot=0.10 * math.sin(t * 3.2))
    # tira de cinta que se pega torcida
    p = ease_out(prog(t, 1.0, 0.3))
    if p > 0: poly(d, 540, 980, 480, 0.10 * math.sin(t * 3.2), [(-.5, .02), (-.5 + 1.05 * p, -.06 * p + .02), (-.5 + 1.05 * p, .06 * (1 - p) + .05), (-.5, .13)], (245, 236, 200))
    stamp(d, t, 1.9, 540, 1380, 400, 90, "BUENA NOTICIA", fill=Y, size=120)
    slide_line(d, t, 2.5, 540, 1530, "la ciencia está de tu lado", 50, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "A 180 ESTUDIANTES", 124, C)
    slide_line(d, lt, 0.25, 540, 425, "LES DIERON UN REGALO", 104, C)
    e1, e2 = back(prog(lt, 0.5, 0.35)), back(prog(lt, 0.9, 0.35))
    op = ease_in_out(prog(lt, 1.9, 0.4))          # se abren: sale una taza de cada uno
    neat(d, 290, 760 + 150 * op, 330 * e1 * (1 - .35 * op))
    sloppy(d, 790, 760 + 150 * op, 330 * e2 * (1 - .35 * op))
    if op > 0:
        mug(d, 280, 760 - 60 * op, 190 * op); mug(d, 780, 760 - 60 * op, 190 * op)
    pill(d, lt, 0.8, 290, 1090, 380, "PROLIJO", fill=BLUE, ink=C, size=46)
    pill(d, lt, 1.2, 790, 1090, 380, "DESASTRE", fill=R, ink=C, size=46)
    pop_line(d, lt, 2.2, 540, 1270, "ADENTRO, LO MISMO:", 110, C)
    pop_line(d, lt, 2.45, 540, 1410, "UNA TAZA", 150, Y)
    slide_line(d, lt, 2.8, 540, 1540, FUENTE, 34, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "¿CUÁL GUSTÓ MÁS?", 130, C)
    # balanza que duda y se inclina hacia el desastre
    e = back(prog(lt, 0.2, 0.4))
    if e > 0.02:
        px, py = 540, 560
        a = 0.07 * math.sin(lt * 7) * (1 - prog(lt, 1.2, 0.3)) + 0.26 * back(prog(lt, 1.3, 0.5))
        L = 330 * e
        d.line([S(px), S(py), S(px), S(1130)], fill=C, width=S(18))
        rrect(d, px - 150, 1120, px + 150, 1150, 14, fill=C)
        xl, yl = px - math.cos(a) * L, py - math.sin(a) * L
        xr, yr = px + math.cos(a) * L, py + math.sin(a) * L
        d.line([S(xl), S(yl), S(xr), S(yr)], fill=C, width=S(18))
        circle(d, px, py, 28, fill=Y)
        for x, y, f in ((xl, yl, neat), (xr, yr, sloppy)):
            d.line([S(x), S(y), S(x - 110), S(y + 300)], fill=G, width=S(6)); d.line([S(x), S(y), S(x + 110), S(y + 300)], fill=G, width=S(6))
            rrect(d, x - 140, y + 295, x + 140, y + 319, 12, fill=C)
            f(d, x, y + 205, 175 * e)
        if lt > 1.8:
            for k in range(4):
                q = (lt * 0.7 + k / 4) % 1
                heart(d, 850 + 90 * math.sin(k * 2.3 + q * 3), 720 - q * 330, 70, mix(K, R, math.sin(math.pi * q)))
    pop_line(d, lt, 1.8, 540, 1280, "EL MAL ENVUELTO", 140, Y)
    slide_line(d, lt, 2.3, 540, 1400, "misma taza, pero les gustó más", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1480, FUENTE, 34, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "¿POR QUÉ?", 150, C)
    slide_line(d, lt, 0.25, 540, 420, "por lo que esperás antes de abrirlo", 48, C, kind="SemiBold", dy=25)
    y0, y1 = 1130, 520
    real = lerp(y0, y1, 0.52)
    for cx, col, lvl, t0, f in ((300, BLUE, 0.92, 0.5, neat), (780, R, 0.22, 0.9, sloppy)):
        e = ease_out(prog(lt, t0, 0.3))
        if e <= 0: continue
        rrect(d, cx - 70, y1, cx + 70, y0, 70, fill=mix(K, K2, e))
        h = (y0 - y1 - 140) * lvl * ease_in_out(prog(lt, t0 + 0.1, 0.8))
        rrect(d, cx - 70, y0 - 140 - h, cx + 70, y0, 70, fill=mix(K, col, e))
        f(d, cx, 1235, 130 * e)
    slide_line(d, lt, 0.9, 540, 1130, "expectativa", 36, G, kind="Bold", dy=10)
    p = ease_out(prog(lt, 1.9, 0.4))
    if p > 0:
        xx = 540
        d.line([S(xx - 440 * p), S(real), S(xx + 440 * p), S(real)], fill=Y, width=S(12))
        rrect(d, 540 - 125 * p, real - 42, 540 + 125 * p, real + 42, 42, fill=Y)
        text_c(d, 540, real, "el regalo", "Black", 38, K, alpha=p, bg=Y)
    pop_line(d, lt, 2.4, 290, 1390, "DECEPCIÓN", 106, C)
    pop_line(d, lt, 2.7, 790, 1390, "¡SORPRESA!", 106, Y)
    slide_line(d, lt, 2.9, 540, 1500, "muy prolijo = esperás algo mejor", 46, C, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    p = ease_out(prog(lt, 1.7, 0.35))
    warning(d, 540, 330, 230 * back(prog(lt, 0.05, 0.35)), rot=0.08 * math.sin(lt * 12) * (1 - prog(lt, 0.4, 0.5)))
    pop_line(d, lt, 0.2, 540, 530, "OJO: DEPENDE DE QUIÉN", 108, C)
    for k, (y, tit, sub, f, t0, col) in enumerate((
            (640, "UN AMIGO", "gusta más el desastre", sloppy, 0.6, Y),
            (990, "UN CONOCIDO", "gusta más el prolijo", neat, 1.5, BLUE))):
        q = ease_out(prog(lt, t0, 0.35))
        if q <= 0: continue
        dx = (1 - q) * (900 if k else -900)
        rrect(d, 80 + dx, y, 1000 + dx, y + 310, 50, fill=K2, outline=col, width=8)
        f(d, 255 + dx, y + 165, 200)
        text_l(d, 420 + dx, y + 115, tit, "A", 108, C)
        text_l(d, 422 + dx, y + 220, sub, "Bold", 44, col if k == 0 else (130, 170, 255))
    slide_line(d, lt, 2.3, 540, 1390, "ahí el envoltorio dice \"me importás\"", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1470, "261 adultos · J. of Consumer Psychology, 2019", 34, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 290, "ESTA NAVIDAD:", 130, Y)
    slide_line(d, lt, 0.25, 540, 430, "CON AMIGOS, RELAJATE", 108, C)
    slide_line(d, lt, 0.45, 540, 555, "CON EL JEFE, ESMERATE", 108, C)
    y = 860 + 14 * math.sin(lt * 4)
    neat(d, 300, y, 300 * back(prog(lt, 0.7, 0.35)), rot=-0.06)
    sloppy(d, 780, 1720 - y, 300 * back(prog(lt, 0.85, 0.35)), rot=0.08)
    pop_line(d, lt, 1.1, 540, 860, "O", 120, G)
    pop_line(d, lt, 1.3, 540, 1160, "¿Y VOS?", 170, Y)
    pop_line(d, lt, 1.55, 540, 1320, "¿PROLIJO O DESASTRE?", 106, C)
    slide_line(d, lt, 1.9, 540, 1440, "contalo en los comentarios", 50, C, kind="SemiBold", dy=25)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump"); ev(0.15, "pop", 0.2); ev(0.3, "rustle"); ev(0.35, "pop", -0.2); ev(1.0, "swipe", 0.3); ev(1.3, "click"); ev(1.4, "rustle", -0.3); ev(1.9, "stamp"); ev(2.5, "tap")
ev(4.1, "tap", -0.2); ev(4.25, "tap", 0.2); ev(4.5, "pop", -0.5); ev(4.8, "tap", -0.5); ev(4.9, "pop", 0.5); ev(5.2, "tap", 0.5)
ev(5.7, "rustle"); ev(6.0, "ding"); ev(6.2, "pop"); ev(6.45, "thump"); ev(6.8, "tap")
ev(8.1, "tap"); ev(8.25, "pop")
for k in range(6): ev(8.5 + k * 0.14, "tick", 0.4 if k % 2 else -0.4)
ev(9.35, "swipe", 0.3); ev(9.65, "thump", 0.3); ev(9.8, "pop"); ev(9.9, "shimmer"); ev(10.3, "tap"); ev(10.6, "tap", 0.2)
ev(12.1, "tap"); ev(12.25, "tap", 0.2)
for k in range(8): ev(12.6 + k * 0.1, "tick", -0.4 if k < 5 else 0.4)
ev(13.9, "swipe"); ev(14.2, "ding"); ev(14.4, "thump", -0.4); ev(14.7, "pop", 0.4); ev(14.8, "shimmer"); ev(14.95, "tap")
ev(16.05, "buzz"); ev(16.2, "pop"); ev(16.6, "swipe", -0.5); ev(16.85, "tap", -0.3); ev(17.5, "swipe", 0.5); ev(17.75, "thump", 0.3); ev(18.3, "tap"); ev(18.6, "tap", 0.2)
ev(20.05, "ding"); ev(20.25, "tap", -0.2); ev(20.45, "tap", 0.2); ev(20.7, "pop", -0.5); ev(20.85, "rustle", 0.5); ev(21.1, "click"); ev(21.3, "thump"); ev(21.55, "pop"); ev(21.9, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
