"""Short 2026-12-14 15:00 — Cómo te enganchan las apps.
Facebook (2017) contaba cada emoji, incluido el de enojo, 5 veces más que un like; en 2019 sus científicos vieron que
los posts con "me enoja" traían más desinformación, toxicidad y noticias de baja calidad; 2018 enojo a 4, al final a 0:
menos desinformación y contenido perturbador, y la actividad de los usuarios no cambió.
Fuente: Washington Post 26/10/2021 (documentos de Frances Haugen), vía The Week y Nieman Lab (oct. 2021).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

ORANGE = (255, 120, 40)

def angry(d, cx, cy, r, col=ORANGE, ink=K, puff=0.0):
    """Carita enojada genérica (dibujada a mano)."""
    rr = r * (1 + 0.05 * puff)
    circle(d, cx, cy, rr, fill=col)
    for s in (-1, 1):
        ex, ey = cx + s * rr * 0.36, cy - rr * 0.02
        circle(d, ex, ey, rr * 0.11, fill=ink)
        d.line([S(cx + s * rr * 0.15), S(cy - rr * 0.22), S(cx + s * rr * 0.58), S(cy - rr * 0.38)], fill=ink, width=int(S(max(4, rr * 0.1))))
    d.arc([S(cx - rr * 0.38), S(cy + rr * 0.3), S(cx + rr * 0.38), S(cy + rr * 0.8)], 200, 340, fill=ink, width=int(S(max(4, rr * 0.09))))

def post_card(d, cx, cy, w, h, col=K2, accent=R):
    if w < 260 or h < 220: return
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30, fill=col, outline=(70, 70, 70), width=4)
    circle(d, cx - w / 2 + 60, cy - h / 2 + 60, 30, fill=accent)
    rrect(d, cx - w / 2 + 110, cy - h / 2 + 40, cx + w / 4, cy - h / 2 + 62, 10, fill=(90, 90, 90))
    rrect(d, cx - w / 2 + 110, cy - h / 2 + 74, cx, cy - h / 2 + 90, 8, fill=(70, 70, 70))
    for k in range(3):
        rrect(d, cx - w / 2 + 40, cy - h / 2 + 130 + k * 38, cx + w / 2 - 40 - k * 60, cy - h / 2 + 150 + k * 38, 10, fill=(80, 80, 80))

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        for k in range(5, 0, -1):
            circle(d, 540, 560, 150 + k * 36 * e, fill=mix(K, (90, 30, 10), 0.06 * (6 - k) * e))
        sx, sy = shake(t, 0.9, 0.5, 14)
        angry(d, 540 + sx, 560 + sy, 200 * e, puff=0.5 + 0.5 * math.sin(t * 7))
    pop_line(d, t, 0.3, 540, 960, "¿POR QUÉ HAY", 140, C)
    pop_line(d, t, 0.55, 540, 1120, "TANTO ENOJO", 160, R)
    pop_line(d, t, 0.8, 540, 1280, "EN TUS REDES?", 140, C)
    slide_line(d, t, 1.6, 540, 1420, "no es casualidad", 50, Y, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "EN 2017 FACEBOOK", 110, C)
    slide_line(d, lt, 0.3, 540, 400, "les puso puntos a las reacciones", 46, C, kind="SemiBold", dy=25)
    # fila 1: like = 1 punto
    p1 = prog(lt, 0.6, 0.3)
    if p1 > 0:
        rrect(d, 110, 520, 970, 700, 40, fill=K2)
        text_l(d, 160, 610, "1 LIKE", "A", 90, C)
        circle(d, 800, 610, 46 * back(p1), fill=Y)
        text_c(d, 800, 610, "1", "Black", 50, K, scale=back(p1), bg=Y)
    # fila 2: emoji = 5 puntos
    p2 = prog(lt, 1.2, 0.3)
    if p2 > 0:
        rrect(d, 110, 760, 970, 1000, 40, fill=K2)
        angry(d, 220, 880, 70 * back(p2))
        text_l(d, 320, 880, "1 EMOJI", "A", 90, C)
        for k in range(5):
            pk = back(prog(lt, 1.5 + k * 0.17, 0.25))
            if pk > 0.02:
                cx = 700 + (k % 3) * 95
                cy = 840 + (k // 3) * 85
                circle(d, cx, cy, 38 * pk, fill=Y)
                text_c(d, cx, cy, "1", "Black", 40, K, scale=pk, bg=Y)
    sx, sy = shake(lt, 2.6, 0.35, 14)
    pop_line(d, lt, 2.5, 540 + sx, 1170 + sy, "5 VECES MÁS", 170, Y, dur=0.28)
    slide_line(d, lt, 2.9, 540, 1310, "cada emoji, también el de enojo", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 3.0, 540, 1375, "Washington Post, oct. 2021 (documentos internos)", 36, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "MÁS PUNTOS =", 120, C)
    pop_line(d, lt, 0.35, 540, 430, "MÁS GENTE LO VE", 130, Y)
    g = ease_in_out(prog(lt, 0.8, 1.6))
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        sc = (0.75 + 0.45 * g) * e
        post_card(d, 540, 820, 560 * sc, 300 * sc)
    # ojitos que se multiplican alrededor del post
    n = int(g * 10)
    for k in range(n):
        a = k / 10 * math.tau + lt * 0.4
        x, y = 540 + math.cos(a) * 400, 820 + math.sin(a) * 260
        circle(d, x, y, 34, fill=C)
        circle(d, x, y, 15, fill=K)
    for k in range(3):
        pk = prog(lt, 1.6 + k * 0.25, 0.3)
        if pk > 0:
            angry(d, 300 + k * 240, 1170 - 30 * ease_out(pk), 55 * back(pk))
    slide_line(d, lt, 2.4, 540, 1340, "lo que daba bronca", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1405, "se mostraba más arriba en tu inicio", 46, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "SUS PROPIOS", 120, C)
    slide_line(d, lt, 0.25, 540, 400, "CIENTÍFICOS VIERON", 110, Y)
    slide_line(d, lt, 0.5, 540, 510, "que los posts con \"me enoja\" traían más:", 44, C, kind="SemiBold", dy=25)
    rows = ["DESINFORMACIÓN", "TOXICIDAD", "NOTICIAS FLOJAS"]
    for k, txt in enumerate(rows):
        p = prog(lt, 0.9 + k * 0.45, 0.3)
        if p <= 0: continue
        e = ease_out(p)
        y = 640 + k * 190
        x0 = lerp(-900, 110, e)
        rrect(d, x0, y, x0 + 860, y + 150, 40, fill=K2)
        warning(d, x0 + 100, y + 75, 110, col=R, ink=C)
        text_l(d, x0 + 190, y + 75, txt, "A", 80, C)
    slide_line(d, lt, 2.6, 540, 1290, "documentos internos de 2019", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1350, "Washington Post, oct. 2021 (Facebook Papers)", 36, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "¿QUÉ HICIERON?", 120, C)
    vals = [(0.4, "5", "2017"), (1.0, "4", "2018"), (1.6, "0", "AL FINAL")]
    cur = None
    for t0, v, lab in vals:
        if lt >= t0: cur = (t0, v, lab)
    if cur:
        t0, v, lab = cur
        sx, sy = shake(lt, t0, 0.3, 12)
        col = R if v != "0" else GREEN
        pop_line(d, lt, t0, 540 + sx, 700 + sy, v, 420, col, dur=0.25)
        pill(d, lt, t0, 540, 980, 420, lab, fill=K2, ink=C, size=46, h=100)
    slide_line(d, lt, 0.4, 540, 1090, "puntos por cada \"me enoja\"", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.1, 540, 1230, "MENOS DESINFORMACIÓN", 96, Y)
    slide_line(d, lt, 2.5, 540, 1350, "y la gente usó la app igual", 50, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 360, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 510, "SI TE DA BRONCA,", 130, Y)
    slide_line(d, lt, 0.45, 540, 650, "NO REACCIONES", 140, Y)
    e = back(prog(lt, 0.7, 0.4))
    if e > 0.02:
        angry(d, 540, 930, 140 * e)
        ban(d, 540, 930, 190 * e, ease_out(prog(lt, 1.0, 0.35)), width=30)
    slide_line(d, lt, 1.5, 540, 1200, "cada reacción le dice a la app:", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.7, 540, 1265, "\"mostrame más de esto\"", 50, Y, kind="Bold", dy=25)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "whoosh"); ev(0.3, "pop", -0.3); ev(0.55, "thump"); ev(0.8, "pop", 0.3); ev(0.9, "buzz"); ev(1.6, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3); ev(4.6, "pop", -0.2); ev(5.2, "pop", 0.2)
for k in range(5): ev(5.5 + k * 0.17, "tick", 0.3 if k % 2 else -0.3)
ev(6.5, "stamp"); ev(6.9, "tap")
ev(8.1, "tap"); ev(8.35, "pop"); ev(8.4, "whoosh")
for k in range(10): ev(8.8 + k * 0.16, "click", 0.3 if k % 2 else -0.3)
ev(9.6, "pop", -0.4); ev(9.85, "pop"); ev(10.1, "pop", 0.4); ev(10.4, "tap"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.25, "tap"); ev(12.5, "tap")
ev(12.9, "swipe", -0.3); ev(13.0, "thump"); ev(13.35, "swipe"); ev(13.45, "thump"); ev(13.8, "swipe", 0.3); ev(13.9, "thump")
ev(14.6, "tap"); ev(14.8, "tap")
ev(16.1, "tap"); ev(16.4, "stamp"); ev(16.4, "tap"); ev(17.0, "stamp"); ev(17.6, "stamp"); ev(17.7, "ding"); ev(18.1, "pop"); ev(18.5, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.7, "pop"); ev(21.0, "thump"); ev(21.5, "tap"); ev(21.7, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
