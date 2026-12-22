"""Short 2026-12-22 15:00 — Cómo te enganchan las apps: ¿ves la misma portada que tu amigo? Netflix elige la imagen por vos.

Fuentes:
1) Netflix, "The Power of a Picture" (Nick Nelson, 03/05/2016): investigación de 2014 — la imagen fue más del 82% de la
   atención al navegar; cada título se mira 1,8 segundos en promedio; si no te engancha en 90 segundos, te vas.
2) Netflix Tech Blog, "Artwork Personalization at Netflix" (dic. 2017, vía Dezeen 20/12/2017): la portada se elige según lo
   que mirás; misma película: a quien mira romance le muestran la pareja, a quien mira comedia, al actor cómico.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

F1 = "Netflix, \"The Power of a Picture\", 2016"
F2 = "Netflix Tech Blog, dic. 2017 (vía Dezeen)"
BLUE = (70, 120, 230)
PURP = (150, 80, 200)
TEAL = (30, 160, 150)
ORNG = (240, 130, 40)


def poster(d, cx, cy, w, kind, col, a=1.0):
    """Portada de peli inventada: kind 'love' (pareja + corazón), 'fun' (cara riendo), 'dark', 'space', 'car'."""
    if w < 6: return
    h = w * 1.45
    bg = mix(K, col, a)
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w * .08, fill=bg)
    ink = mix(bg, K, .55)
    lite = mix(bg, C, .85)
    if kind == "love":
        person(d, cx - w * .16, cy + h * .08, w * .55, ink)
        person(d, cx + w * .16, cy + h * .08, w * .55, ink)
        heart(d, cx, cy - h * .25, w * .3, lite)
    elif kind == "fun":
        circle(d, cx, cy - h * .02, w * .3, fill=lite)
        circle(d, cx - w * .1, cy - h * .08, w * .035, fill=bg); circle(d, cx + w * .1, cy - h * .08, w * .035, fill=bg)
        d.pieslice([S(cx - w * .17), S(cy - h * .06), S(cx + w * .17), S(cy + h * .12)], 0, 180, fill=bg)
    elif kind == "dark":
        moon(d, cx + w * .12, cy - h * .2, w * .16, col=lite, bg=bg)
        d.polygon([(S(cx - w / 2), S(cy + h * .3)), (S(cx - w * .2), S(cy - h * .02)), (S(cx + w * .05), S(cy + h * .2)),
                   (S(cx + w * .3), S(cy + h * .02)), (S(cx + w / 2), S(cy + h * .3))], fill=ink)
    elif kind == "space":
        circle(d, cx, cy - h * .05, w * .24, fill=lite)
        d.arc([S(cx - w * .4), S(cy - h * .12), S(cx + w * .4), S(cy + h * .02)], 160, 380, fill=ink, width=int(max(1, S(w * .04))))
    elif kind == "car":
        rrect(d, cx - w * .32, cy - h * .02, cx + w * .32, cy + h * .1, w * .05, fill=lite)
        rrect(d, cx - w * .18, cy - h * .1, cx + w * .14, cy, w * .05, fill=lite)
        circle(d, cx - w * .18, cy + h * .11, w * .07, fill=ink); circle(d, cx + w * .18, cy + h * .11, w * .07, fill=ink)
    # "título" de la portada
    rrect(d, cx - w * .32, cy + h * .34, cx + w * .32, cy + h * .4, w * .03, fill=lite)


def eye(d, cx, cy, s, look=0.0, col=C):
    d.chord([S(cx - s), S(cy - s * .55), S(cx + s), S(cy + s * .55)], 0, 360, fill=col)
    circle(d, cx + look * s * .35, cy, s * .32, fill=K)
    circle(d, cx + look * s * .35 + s * .1, cy - s * .1, s * .08, fill=col)


def b1(d, t):
    pop_line(d, t, -0.2, 540, 270, "¿VES LA MISMA", 150, C)
    pop_line(d, t, 0.15, 540, 430, "PORTADA", 200, Y)
    pop_line(d, t, 0.35, 540, 590, "QUE TU AMIGO?", 150, C)
    for k, (cx, kind, col, t0) in enumerate(((300, "love", R, 0.2), (780, "fun", BLUE, 0.45))):
        e = back(prog(t, t0, 0.4))
        if e <= 0.02: continue
        phone(d, cx, 1050, 360 * e, 640 * e, buzz=0.0)
        poster(d, cx, 1050, 240 * e, kind, col)
    pill(d, t, 0.9, 300, 1430, 260, "VOS", fill=C, ink=K, size=44)
    pill(d, t, 1.1, 780, 1430, 260, "TU AMIGO", fill=C, ink=K, size=44)
    stamp(d, t, 1.9, 540, 1050, 200, 110, "¡NO!", fill=Y, size=150)
    slide_line(d, t, 2.5, 540, 1570, "misma peli, otra portada", 50, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "CADA TÍTULO", 140, C)
    slide_line(d, lt, 0.25, 540, 410, "LO MIRÁS SOLO", 110, C)
    # carrusel de portadas pasando rápido
    e = ease_out(prog(lt, 0.3, 0.4))
    kinds = [("dark", PURP), ("car", ORNG), ("love", R), ("space", TEAL), ("fun", BLUE)]
    off = (lt * 520) % 270
    if e > 0:
        for k in range(7):
            x = -140 + k * 270 + off - 270 * e * 0 + (1 - e) * 900
            kd, col = kinds[(k - int(lt * 520 // 270)) % 5]
            poster(d, x, 760, 230, kd, col)
    # contador 0.0 → 1.8
    p = prog(lt, 0.8, 0.9)
    if p > 0:
        val = 1.8 * ease_out(p)
        text_c(d, 540, 1120, f"{val:.1f}".replace(".", ","), "A", 300, Y)
        pop_line(d, lt, 1.75, 540, 1360, "SEGUNDOS", 130, C)
    slide_line(d, lt, 2.3, 540, 1490, "y decidís si lo mirás o lo pasás", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1570, F1, 34, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "¿Y QUÉ MIRÁS?", 140, C)
    p = ease_out(prog(lt, 0.4, 1.1))
    e = back(prog(lt, 0.25, 0.4))
    if e > 0.02:
        donut(d, 540, 760, 300 * e, 0.82 * p, f"{int(round(82 * p))}%", col=Y)
    # ojito que mira a la portada
    q = back(prog(lt, 1.5, 0.35))
    if q > 0.02:
        poster(d, 885, 1000, 150 * q, "space", TEAL)
        eye(d, 195, 1000, 80 * q, look=0.9)
    pop_line(d, lt, 1.7, 540, 1240, "LA IMAGEN", 160, Y)
    slide_line(d, lt, 2.2, 540, 1370, "más del 82% de tu atención al elegir", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1450, F1, 34, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "POR ESO TE ARMAN", 120, C)
    slide_line(d, lt, 0.25, 540, 400, "UNA PORTADA A MEDIDA", 110, Y)
    # una peli en el medio que se "abre" en dos portadas distintas
    sp = ease_in_out(prog(lt, 1.0, 0.6))
    e = back(prog(lt, 0.4, 0.35))
    if e > 0.02:
        if sp < 1:
            poster(d, 540, 800, 260 * e, "space", G, a=1 - sp)
        for side, kind, col, lab, sub in ((-1, "love", R, "MIRÁS ROMANCE", "te muestran la pareja"),
                                          (1, "fun", BLUE, "MIRÁS COMEDIA", "te muestran al cómico")):
            if sp <= 0: continue
            x = 540 + side * 255 * sp
            poster(d, x, 800, 260 * sp, kind, col)
            text_c(d, x, 1080, lab, "A", 64, C, alpha=sp)
            text_c(d, x, 1150, sub, "SemiBold", 34, mix(K, Y, sp))
    pop_line(d, lt, 2.1, 540, 1320, "MISMA PELI", 150, C)
    slide_line(d, lt, 2.5, 540, 1440, "elegida según lo que ya viste", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1520, F2, 34, G, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "TIENEN POCO TIEMPO", 120, C)
    p = prog(lt, 0.4, 2.0)
    e = back(prog(lt, 0.2, 0.35))
    if e > 0.02:
        clock(d, 540, 680, 240 * e, p, turns=1, fill_deg=360)
    pop_line(d, lt, 1.0, 540, 1030, "90 SEGUNDOS", 170, Y)
    slide_line(d, lt, 1.4, 540, 1170, "si no te enganchan, te vas a otra cosa", 46, C, kind="SemiBold", dy=25)
    stamp(d, t, 18.3, 540, 1360, 380, 85, "PELEAN POR TU OJO", fill=R, ink=C, size=100)
    slide_line(d, lt, 2.8, 540, 1510, F1, 34, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 270, "LA FOTO ES CEBO", 140, Y)
    slide_line(d, lt, 0.3, 540, 400, "leé de qué trata antes de darle play", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        poster(d, 540, 700, 220 * e, "love", R, a=1.0)
        # anzuelo colgando sobre la portada
        yy = 520 + 10 * math.sin(lt * 4)
        d.line([S(540), S(470), S(540), S(yy)], fill=C, width=S(6))
        d.arc([S(510), S(yy - 10), S(570), S(yy + 50)], 0, 200, fill=C, width=S(8))
    pop_line(d, lt, 1.2, 540, 1080, "¿Y VOS?", 170, Y)
    pop_line(d, lt, 1.45, 540, 1240, "¿TE ENGAÑÓ UNA PORTADA?", 88, C)
    slide_line(d, lt, 1.8, 540, 1360, "contalo en los comentarios", 50, C, kind="SemiBold", dy=25)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump"); ev(0.15, "pop", 0.2); ev(0.25, "pop", -0.4); ev(0.35, "pop"); ev(0.5, "pop", 0.4); ev(0.9, "tap", -0.4); ev(1.1, "tap", 0.4)
ev(1.7, "stamp"); ev(2.5, "tap")
ev(4.1, "tap"); ev(4.25, "tap", 0.2); ev(4.3, "swipe")
for k in range(9): ev(4.8 + k * 0.1, "tick", -0.3 if k % 2 else 0.3)
ev(5.75, "thump"); ev(6.3, "tap"); ev(6.6, "tap", 0.2)
ev(8.1, "tap"); ev(8.25, "pop")
for k in range(10): ev(8.4 + k * 0.11, "tick", 0.2)
ev(9.5, "pop", 0.4); ev(9.55, "pop", -0.4); ev(9.7, "thump"); ev(10.2, "tap"); ev(10.5, "tap", 0.2)
ev(12.1, "tap"); ev(12.25, "tap", 0.2); ev(12.4, "pop"); ev(13.0, "swipe"); ev(13.2, "shimmer"); ev(14.1, "thump"); ev(14.5, "tap"); ev(14.7, "tap", 0.2)
ev(16.1, "tap"); ev(16.2, "pop")
for k in range(10): ev(16.5 + k * 0.2, "tick", 0.15 if k % 2 else -0.15)
ev(17.0, "thump"); ev(17.4, "tap"); ev(18.1, "stamp"); ev(18.8, "tap", 0.2)
ev(20.05, "ding"); ev(20.3, "tap"); ev(20.5, "pop"); ev(20.6, "swipe", 0.3); ev(21.2, "thump"); ev(21.45, "pop"); ev(21.8, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
