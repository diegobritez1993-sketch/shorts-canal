"""Short 2026-12-12 15:00 — Cómo te enganchan las apps: Instagram ya lo sabía (investigación interna y la imagen corporal).

Fuentes:
- The Wall Street Journal, "The Facebook Files" (14/09/2021), vía Al Jazeera 14/09/2021: documentos internos de
  Facebook; diapositiva de una presentación interna de 2019: "We make body image issues worse for one in three teen
  girls"; otra: "Social comparison is worse on Instagram".
- Respuesta de Meta, "What Our Research Really Says About Teen Well-Being and Instagram" (about.fb.com, sept. 2021):
  aclara que es 1 de cada 3 de las chicas que YA tenían problemas con su imagen corporal (no de todas las chicas);
  encuesta a 1.296 adolescentes de EE.UU. y 1.309 del Reino Unido.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def doc(d, cx, cy, w, h, rot_shift=0.0, lines=6, col=C, redact=True):
    """Hoja de documento con renglones tachados (censurados)."""
    x0, y0 = cx - w / 2 + rot_shift, cy - h / 2
    rrect(d, x0, y0, x0 + w, y0 + h, 18, fill=col)
    for k in range(lines):
        y = y0 + h * 0.16 + k * (h * 0.7 / lines)
        ln = w * (0.78 if k % 3 else 0.55)
        rrect(d, x0 + w * 0.11, y, x0 + w * 0.11 + ln, y + h * 0.045, 6, fill=K if (redact and k % 2 == 1) else (170, 170, 170))

def b1(d, t):
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        doc(d, 540, 560, 420 * e, 540 * e)
    if t > 0.9:
        stamp(d, t, 0.9, 560, 600, 230, 70, "INTERNO", fill=R, ink=C, size=100)
    pop_line(d, t, 0.1, 540, 1030, "INSTAGRAM", 160, C)
    pop_line(d, t, 0.35, 540, 1200, "YA LO SABÍA", 170, Y)
    slide_line(d, t, 1.4, 540, 1360, "y estaba en sus propios estudios", 52, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "EN 2021 SALIERON", 110, C)
    pop_line(d, lt, 0.35, 540, 440, "A LA LUZ", 150, Y)
    # hojas que vuelan desde una carpeta
    pf = back(prog(lt, 0.3, 0.3))
    if pf > 0.02:
        rrect(d, 540 - 230 * pf, 980, 540 + 230 * pf, 1180, 26, fill=Y)
        rrect(d, 540 - 230 * pf, 950, 540 - 60 * pf, 1000, 18, fill=Y)
    for k in range(5):
        p = ease_out(prog(lt, 0.7 + k * 0.18, 0.7))
        if p <= 0: continue
        ang = (-60 + k * 30)
        x = 540 + math.sin(math.radians(ang)) * 340 * p
        y = 960 - 320 * p + abs(ang) * 1.6 * p
        doc(d, x, y, 150, 190, lines=4)
    slide_line(d, lt, 1.6, 540, 1300, "documentos internos de Facebook", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.75, 540, 1365, "que consiguió un diario de EE.UU.", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1500, "The Wall Street Journal, “The Facebook Files”, sept. 2021", 30, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "UNA DIAPOSITIVA", 110, C)
    slide_line(d, lt, 0.3, 540, 420, "INTERNA DE 2019:", 110, Y)
    p = ease_out(prog(lt, 0.5, 0.35))
    if p > 0.02:
        top = 560 + (1 - p) * 120
        rrect(d, 90, top, 990, top + 680, 36, fill=K2, outline=Y, width=6)
        text_c(d, 180, top + 95, "“", "A", 150, Y, bg=K2)
        qs = ["hacemos que los problemas", "de imagen corporal", "empeoren en", "1 de cada 3", "chicas adolescentes”"]
        for k, q in enumerate(qs):
            pk = prog(lt, 0.8 + k * 0.22, 0.25)
            if pk <= 0: continue
            big = (k == 3)
            text_c(d, 540, top + 150 + k * 95 + (20 if big else 0) + (45 if k == 4 else 0), q, "A" if big else "Bold", 96 if big else 52,
                   R if big else C, alpha=clamp(pk * 2), bg=K2)
    slide_line(d, lt, 2.2, 540, 1320, "(traducido del inglés)", 34, G, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.3, 540, 1380, "WSJ / Al Jazeera, 14/09/2021", 30, G, kind="SemiBold", dy=20)

def girl(d, cx, cy, s, col):
    person(d, cx, cy, s, col)
    # pelo largo
    d.chord([S(cx - s * 0.22), S(cy - s * 0.5), S(cx + s * 0.22), S(cy - s * 0.06)], 160, 380, fill=col)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "OJO: DE LAS QUE", 110, C)
    slide_line(d, lt, 0.3, 540, 410, "YA SE SENTÍAN MAL", 110, Y)
    slide_line(d, lt, 0.5, 540, 520, "con su cuerpo", 52, C, kind="SemiBold", dy=25)
    for k in range(3):
        p = back(prog(lt, 0.7 + k * 0.15, 0.3))
        if p <= 0.02: continue
        red = (k == 1) and lt > 1.6
        sc = 1.15 if red else 1.0
        sx, sy = shake(lt, 1.6, 0.4, 14) if k == 1 else (0, 0)
        girl(d, 260 + k * 280 + sx, 840 + sy, 300 * p * sc, R if red else (90, 90, 90))
    pop_line(d, lt, 1.7, 540, 1140, "1 DE CADA 3", 150, R)
    slide_line(d, lt, 2.0, 540, 1280, "dijo que Instagram la hacía sentir peor", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1420, "Meta, “What Our Research Really Says…”, 2021", 30, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "SEGÚN SUS", 110, C)
    slide_line(d, lt, 0.25, 540, 410, "INVESTIGADORES:", 110, C)
    pop_line(d, lt, 0.5, 540, 560, "LA COMPARACIÓN", 140, Y)
    # tu foto real vs foto "perfecta"
    for side, x in ((0, 300), (1, 780)):
        p = back(prog(lt, 0.9 + side * 0.3, 0.3))
        if p <= 0.02: continue
        rrect(d, x - 170 * p, 980 - 230 * p, x + 170 * p, 980 + 230 * p, 34, fill=K2, outline=C, width=6)
        person(d, x, 1010, 260 * p, (110, 110, 110) if side == 0 else Y)
        if side == 1 and p > 0.6:
            for k in range(4):
                a = lt * 2 + k * 1.6
                sx = x + math.cos(a) * 130
                sy = 900 + math.sin(a) * 110
                d.polygon([(S(sx), S(sy - 22)), (S(sx + 8), S(sy)), (S(sx), S(sy + 22)), (S(sx - 8), S(sy))], fill=C)
    if lt > 1.4:
        pop_line(d, lt, 1.4, 540, 980, "≠", 140, R, kind="Bold")
    slide_line(d, lt, 1.3, 300, 1260, "tu vida real", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 1.5, 780, 1260, "lo mejor de otros", 44, Y, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.2, 540, 1410, "“la comparación social es peor en Instagram”", 40, C, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 300, "EL TRUCO:", 120, C)
    slide_line(d, lt, 0.25, 540, 440, "DEJÁ DE SEGUIR", 130, Y)
    slide_line(d, lt, 0.4, 540, 570, "a quien te hace sentir mal", 50, C, kind="SemiBold", dy=25)
    p = ease_out(prog(lt, 0.6, 0.3))
    if p > 0.02:
        q = ease_in_out(prog(lt, 1.1, 0.3))
        toggle_row(d, 110, 680 + (1 - p) * 60, "Siguiendo", 1 - q)
    slide_line(d, lt, 1.4, 540, 940, "y si te sentís mal seguido, hablalo con alguien", 40, C, kind="SemiBold", dy=20)
    pill(d, lt, 1.9, 540, 1120, 820, "¿TE PASÓ? SÍ O NO", fill=R, ink=C, size=52, h=112)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.05, "pop"); ev(0.1, "pop", -0.2); ev(0.35, "thump"); ev(0.75, "whoosh"); ev(0.9, "stamp", 0.2)
ev(1.4, "tap", 0.2)
ev(4.1, "tap"); ev(4.35, "thump"); ev(4.3, "pop", -0.3)
for k in range(5): ev(4.7 + k * 0.18, "rustle", -0.5 + k * 0.25)
ev(5.6, "tap"); ev(5.75, "tap", 0.3); ev(6.2, "click", 0.3)
ev(8.1, "tap"); ev(8.3, "tap", 0.2); ev(8.5, "swipe")
for k in range(5): ev(8.8 + k * 0.22, "tap" if k != 3 else "thump", -0.3 + k * 0.15)
ev(10.2, "click")
ev(12.1, "tap"); ev(12.3, "tap", 0.2); ev(12.5, "tap", -0.2)
for k in range(3): ev(12.7 + k * 0.15, "pop", -0.4 + k * 0.4)
ev(13.6, "buzz"); ev(13.7, "stamp"); ev(14.0, "tap", 0.2); ev(14.5, "click")
ev(16.1, "tap"); ev(16.25, "tap", 0.2); ev(16.5, "thump"); ev(16.9, "pop", -0.4); ev(17.2, "pop", 0.4); ev(17.25, "shimmer", 0.4)
ev(17.4, "thump"); ev(17.3, "tap", -0.3); ev(17.5, "tap", 0.3); ev(18.2, "tap")
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.4, "tap", 0.2); ev(20.6, "swipe"); ev(21.1, "toggle", 0.3); ev(21.4, "tap"); ev(21.9, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
