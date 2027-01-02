"""Short 2027-01-02 15:00 — Curiosidades y hábitos (dinero / felicidad).
¿Si ganás la lotería serías más feliz? Brickman, Coates y Janoff-Bulman (1978): 22 ganadores de la lotería de
Illinois (US$ 50.000 o más), 22 personas comunes del mismo barrio y 29 personas que quedaron con parálisis por un
accidente. Felicidad actual (escala 0-5): ganadores 4,00; comunes 3,82 (sin diferencia significativa);
accidentados 2,96. Además los ganadores disfrutaban MENOS los placeres cotidianos. Adaptación hedónica.
Fuentes: Brickman, Coates y Janoff-Bulman, "Lottery winners and accident victims: is happiness relative?",
Journal of Personality and Social Psychology 36(8), 917-927, 1978 (World Database of Happiness, Univ. Erasmus).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

GOLD = (255, 190, 40)

def ticket(d, cx, cy, w, h, rot_t=0.0):
    """Billete de lotería con bordes dentados y números."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    rrect(d, x0, y0, x1, y1, 26, fill=Y)
    for k in range(7):
        yy = y0 + h * (k + 0.5) / 7
        circle(d, x0, yy, h * 0.045, fill=K)
        circle(d, x1, yy, h * 0.045, fill=K)
    d.line([S(x0 + w * 0.28), S(y0 + 20), S(x0 + w * 0.28), S(y1 - 20)], fill=K, width=S(5))
    if w > 300:
        text_c(d, x0 + w * 0.14, cy, "$", "A", int(h * 0.55), K, bg=Y)
        text_c(d, x0 + w * 0.64, cy - h * 0.16, "LOTERÍA", "A", int(h * 0.26), K, bg=Y)
        text_c(d, x0 + w * 0.64, cy + h * 0.2, "07 · 13 · 21 · 42", "Black", int(h * 0.13), K, bg=Y)

def coins(d, t, t0, n=14, seed=5):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(80, 1000)
        sp = rnd.uniform(500, 900)
        y = -80 + (t - t0 - rnd.uniform(0, 1.2)) * sp
        if -80 < y < 760:
            r = rnd.uniform(26, 44)
            circle(d, x, y, r, fill=GOLD)
            circle(d, x, y, r * 0.68, outline=K, width=4)

def smile(d, cx, cy, r, m, col=C):
    """Carita; m = curvatura de la boca (1 = sonrisa, 0 = neutra)."""
    circle(d, cx, cy, r, fill=col)
    for s in (-1, 1):
        circle(d, cx + s * r * 0.35, cy - r * 0.18, r * 0.1, fill=K)
    if m > 0.08:
        hh = r * 0.35 * m
        d.arc([S(cx - r * 0.45), S(cy + r * 0.2 - hh), S(cx + r * 0.45), S(cy + r * 0.2 + hh)], 20, 160, fill=K, width=int(S(max(6, r * 0.09))))
    else:
        d.line([S(cx - r * 0.35), S(cy + r * 0.3), S(cx + r * 0.35), S(cy + r * 0.3)], fill=K, width=int(S(max(6, r * 0.09))))

def mug(d, cx, cy, s, col, t):
    rrect(d, cx - s * 0.4, cy - s * 0.35, cx + s * 0.3, cy + s * 0.45, s * 0.1, fill=col)
    d.arc([S(cx + s * 0.15), S(cy - s * 0.2), S(cx + s * 0.6), S(cy + s * 0.25)], -90, 90, fill=col, width=int(S(s * 0.09)))
    for k in range(3):
        xx = cx - s * 0.22 + k * s * 0.18
        ph = (t * 0.8 + k * 0.33) % 1.0
        circle(d, xx + math.sin(ph * 6 + k) * 10, cy - s * 0.45 - ph * s * 0.6, s * 0.05 * (1 - ph) + 2, fill=mix(K, col, 1 - ph))

def b1(d, t):
    coins(d, t, 0.3)
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        ticket(d, 540, 560, 760 * e, 340 * e)
    pop_line(d, t, 0.0, 540, 940, "¿SI GANÁS", 150, C, dur=0.25)
    pop_line(d, t, 0.25, 540, 1110, "LA LOTERÍA", 170, Y)
    pop_line(d, t, 1.2, 540, 1290, "SERÍAS MÁS", 120, C)
    pop_line(d, t, 1.45, 540, 1430, "FELIZ?", 170, C)
    slide_line(d, t, 2.3, 540, 1590, "la ciencia ya lo midió", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 280, "EN 1978 COMPARARON", 100, C)
    slide_line(d, lt, 0.25, 540, 395, "3 GRUPOS", 130, Y)
    rows = [(0.6, "22", "GANADORES", "de US$ 50.000 o más", Y),
            (1.3, "22", "PERSONAS COMUNES", "del mismo barrio", C),
            (2.0, "29", "CON PARÁLISIS", "por un accidente", (150, 180, 255))]
    for k, (t0, n, lab, sub, col) in enumerate(rows):
        p = ease_out(prog(lt, t0, 0.35))
        if p <= 0: continue
        y = 620 + k * 330
        x = lerp(-600, 0, p)
        rrect(d, 90 + x, y - 130, 990 + x, y + 130, 44, fill=K2)
        person(d, 220 + x, y + 10, 190, col)
        text_l(d, 340 + x, y - 55, n, "A", 120, col)
        text_l(d, 480 + x, y - 50, lab, "A", 62, C)
        text_l(d, 480 + x, y + 50, sub, "SemiBold", 38, C)
    slide_line(d, lt, 2.6, 540, 1620, "lotería del estado de Illinois (EE.UU.)", 38, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 280, "¿QUIÉN ERA", 110, C)
    pop_line(d, lt, 0.25, 540, 410, "MÁS FELIZ?", 150, Y)
    slide_line(d, lt, 0.5, 540, 515, "felicidad de 0 a 5", 44, C, kind="SemiBold", dy=20)
    base = 1250
    bars = [(0.7, 4.00, "4,00", "GANADORES", Y), (1.0, 3.82, "3,82", "COMUNES", C), (1.3, 2.96, "2,96", "ACCIDENTE", (150, 180, 255))]
    for k, (t0, v, lab, name, col) in enumerate(bars):
        p = ease_in_out(prog(lt, t0, 0.8))
        if p <= 0: continue
        cx = 240 + k * 300
        hgt = 560 * (v / 5) * p
        rrect(d, cx - 100, base - hgt, cx + 100, base, 24, fill=col)
        text_c(d, cx, base - hgt - 55, lab if p > 0.95 else f"{v * p:.2f}".replace(".", ","), "A", 80, C)
        text_c(d, cx, base + 55, name, "Black", 38, C)
    stamp(d, lt, 2.3, 540, 1460, 330, 85, "CASI IGUAL", fill=Y, ink=K, size=110)
    slide_line(d, lt, 2.6, 540, 1610, "ganadores vs. comunes: sin diferencia real", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1670, "Brickman, Coates y Janoff-Bulman, JPSP 1978", 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 280, "Y LOS GANADORES", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "DISFRUTABAN", 140, C)
    pop_line(d, lt, 0.55, 540, 560, "MENOS", 170, R)
    slide_line(d, lt, 0.8, 540, 680, "las cosas chicas del día a día", 48, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.6, 0.4))
    fade = ease_in_out(prog(lt, 1.4, 1.2))
    if e > 0.02:
        mug(d, 330, 1010, 260 * e, mix(Y, G, fade), lt)
        smile(d, 750, 1000, 150 * e, 1 - fade, col=mix(Y, G, fade))
    slide_line(d, lt, 2.2, 540, 1330, "al lado del premio,", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1400, "lo de siempre parecía poco", 50, Y, kind="SemiBold", dy=25)

def treadmill(d, cx, cy, w, t, col=C):
    rrect(d, cx - w / 2, cy, cx + w / 2, cy + 70, 35, fill=K2, outline=col, width=6)
    off = (t * 260) % 80
    for k in range(-1, int(w / 80) + 1):
        x = cx - w / 2 + 40 + k * 80 - off
        if cx - w / 2 + 30 < x < cx + w / 2 - 30:
            d.line([S(x), S(cy + 18), S(x), S(cy + 52)], fill=G, width=S(6))
    d.line([S(cx + w / 2 - 60), S(cy), S(cx + w / 2 - 20), S(cy - 300)], fill=col, width=S(14))
    rrect(d, cx + w / 2 - 110, cy - 330, cx + w / 2 + 30, cy - 290, 16, fill=col)
    # corredor
    ph = t * 9
    hx, hy = cx - 40, cy - 330
    circle(d, hx, hy, 42, fill=Y)
    d.line([S(hx), S(hy + 40), S(hx - 10), S(hy + 180)], fill=Y, width=S(26))
    for s in (-1, 1):
        a = math.sin(ph) * 0.8 * s
        d.line([S(hx - 10), S(hy + 180), S(hx - 10 + math.sin(a) * 120), S(hy + 180 + math.cos(a) * 140)], fill=Y, width=S(24))
        d.line([S(hx - 2), S(hy + 75), S(hx - 2 - math.sin(a) * 100), S(hy + 75 + math.cos(a) * 90)], fill=Y, width=S(20))

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 280, "SE LLAMA", 100, C)
    pop_line(d, lt, 0.25, 540, 410, "ADAPTACIÓN", 150, Y)
    pop_line(d, lt, 0.45, 540, 555, "HEDÓNICA", 150, Y)
    e = ease_out(prog(lt, 0.5, 0.4))
    if e > 0:
        treadmill(d, 540, 1120 + (1 - e) * 300, 760, lt)
    slide_line(d, lt, 1.6, 540, 1330, "te acostumbrás a lo bueno", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.8, 540, 1400, "y volvés a tu ánimo de siempre", 50, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.5, 540, 1560, 760, "CORRÉS Y NO AVANZÁS", fill=R, ink=C, size=46, h=100)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 330, "EL TRUCO:", 130, C)
    pop_line(d, lt, 0.25, 540, 480, "NO ESPERES", 150, Y)
    pop_line(d, lt, 0.45, 540, 630, "EL PREMIO", 150, Y)
    slide_line(d, lt, 0.8, 540, 760, "disfrutá lo chico de hoy", 52, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.7, 0.4))
    if e > 0.02:
        mug(d, 540, 1000, 200 * e, Y, lt)
    pill(d, lt, 1.5, 540, 1270, 900, "¿QUÉ COSA CHICA TE HACE FELIZ?", fill=Y, ink=K, size=42, h=110)
    slide_line(d, lt, 1.8, 540, 1400, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.0, 540, 1470, "(estudio chico y de 1978: tomalo como pista)", 34, G, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
# gancho: billete + monedas
ev(0.0, "thump"); ev(0.05, "pop", -0.2); ev(0.25, "pop", 0.2)
for k in range(8): ev(0.4 + k * 0.17, "click", 0.4 if k % 2 else -0.4)
ev(1.2, "pop", -0.2); ev(1.45, "thump"); ev(2.3, "tap")
# 3 grupos
ev(4.05, "tap"); ev(4.25, "pop"); ev(4.6, "swipe", -0.4); ev(5.3, "swipe", 0); ev(6.0, "swipe", 0.4); ev(6.6, "tap", 0.3)
# barras
ev(8.05, "tap"); ev(8.25, "pop"); ev(8.5, "tap")
for k in range(14): ev(8.7 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(10.1, "stamp"); ev(10.6, "tap"); ev(10.7, "tap", 0.3)
# disfrutan menos
ev(12.05, "tap"); ev(12.3, "pop", -0.2); ev(12.55, "thump"); ev(12.8, "tap"); ev(12.6, "pop")
ev(13.4, "whoosh"); ev(14.2, "tap"); ev(14.4, "tap", 0.3)
# cinta
ev(16.05, "tap"); ev(16.25, "pop", -0.2); ev(16.45, "pop", 0.2)
for k in range(10): ev(16.7 + k * 0.22, "click", 0.25 if k % 2 else -0.25)
ev(17.6, "tap"); ev(17.8, "tap", 0.3); ev(18.5, "thump")
# truco + pregunta
ev(20.05, "tap"); ev(20.25, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.7, "pop"); ev(21.5, "pop"); ev(21.8, "tap"); ev(22.0, "tap", 0.3)

if __name__ == "__main__":
    main(BEATS_EP)
