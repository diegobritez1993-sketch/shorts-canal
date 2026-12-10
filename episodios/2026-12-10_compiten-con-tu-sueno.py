"""Short 2026-12-10 15:00 — Cómo te enganchan las apps: "competimos con el sueño" (maratones de series y sueño).

Fuentes:
- Reed Hastings (CEO de Netflix) en Summit LA, nov. 2017: "we actually compete with sleep... And we're winning!" (Fast Company).
- Exelmans y Van den Bulck, Journal of Clinical Sleep Medicine, 15/08/2017 (comunicado AASM 14/08/2017):
  423 adultos de 18 a 25 años; más del 80% se declaró "binge-watcher"; 98% más probabilidad de mala calidad de sueño;
  más cansancio, más síntomas de insomnio y cabeza más "acelerada" antes de dormir.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

BLUE = (70, 120, 230)

def tv(d, cx, cy, w, h, glow=0.0):
    """Tele / monitor genérico."""
    for k in range(5, 0, -1):
        rrect(d, cx - w / 2 - k * 22, cy - h / 2 - k * 22, cx + w / 2 + k * 22, cy + h / 2 + k * 22, 40 + k * 10,
              fill=mix(K, BLUE, 0.05 * (6 - k) * glow))
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30, fill=K2, outline=C, width=10)
    d.polygon([(S(cx - 70), S(cy + h / 2 + 70)), (S(cx + 70), S(cy + h / 2 + 70)), (S(cx + 30), S(cy + h / 2)), (S(cx - 30), S(cy + h / 2))], fill=C)

def countdown_ring(d, cx, cy, r, frac, num):
    circle(d, cx, cy, r, fill=(40, 40, 40))
    if frac > 0:
        d.pieslice([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], -90, -90 + 360 * frac, fill=Y)
    circle(d, cx, cy, r * 0.78, fill=K2)
    text_c(d, cx, cy, str(num), "A", r * 1.0, C, bg=K2)

def b1(d, t):
    stars(d, t)
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        tv(d, 540, 520, 760 * e, 440 * e, glow=e)
        if e > 0.9:
            text_c(d, 540, 400, "SIGUIENTE CAPÍTULO", "Black", 40, C, bg=K2)
            n = max(1, 5 - int(t / 0.7))
            countdown_ring(d, 540, 560, 120, 1 - (t % 0.7) / 0.7, n)
    pop_line(d, t, 0.25, 540, 1010, "¿“UN CAPÍTULO MÁS”", 115, C)
    pop_line(d, t, 0.55, 540, 1160, "Y YA SON LAS 3?", 150, Y)
    slide_line(d, t, 1.4, 540, 1330, "no es casualidad", 54, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "EL JEFE DE NETFLIX", 110, C)
    slide_line(d, lt, 0.3, 540, 410, "lo dijo en público en 2017:", 48, C, kind="SemiBold", dy=25)
    p = ease_out(prog(lt, 0.5, 0.35))
    if p > 0:
        w = 900 * p
        rrect(d, 540 - w / 2, 520, 540 + w / 2, 1080, 50, fill=Y)
        d.polygon([(S(330), S(1075)), (S(450), S(1075)), (S(300), S(1190))], fill=Y)
        if p > 0.95:
            text_c(d, 540, 640, "“", "A", 200, K, bg=Y)
            pop_line(d, lt, 0.9, 540, 790, "COMPETIMOS", 140, K, bg=Y)
            pop_line(d, lt, 1.15, 540, 940, "CON EL SUEÑO", 140, K, bg=Y)
    sx, sy = shake(lt, 2.3, 0.35, 14)
    pop_line(d, lt, 2.1, 540 + sx, 1310 + sy, "“Y VAMOS GANANDO”", 110, R)
    slide_line(d, lt, 2.6, 540, 1450, "Reed Hastings, CEO de Netflix, 2017 (Fast Company)", 32, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "EL TRUCO:", 110, C)
    slide_line(d, lt, 0.3, 540, 420, "EL OTRO ARRANCA SOLO", 110, Y)
    # tira de capítulos que entran solos uno detrás de otro
    for k in range(4):
        p = back(prog(lt, 0.6 + k * 0.45, 0.3))
        if p <= 0.02: continue
        x = 180 + k * 240
        rrect(d, x - 100 * p, 620 - 75 * p, x + 100 * p, 620 + 75 * p, 22, fill=K2, outline=C if k < 3 else Y, width=6)
        if p > 0.8:
            d.polygon([(S(x - 22), S(590)), (S(x - 22), S(650)), (S(x + 32), S(620))], fill=Y if k == 3 else C)
            text_c(d, x, 730, f"CAP. {k + 1}", "Black", 34, C)
        if k > 0 and p > 0.6:
            d.line([S(x - 140), S(620), S(x - 104), S(620)], fill=Y, width=S(8))
    slide_line(d, lt, 2.4, 540, 900, "no tenés que decidir nada:", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.55, 540, 965, "frenar te toca a vos", 50, Y, kind="SemiBold", dy=25)
    q = ease_in_out(prog(lt, 1.0, 0.3))
    toggle_row(d, 110, 1100, "Reproducción", q, sub="automática", w=860, h=170)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "ESTUDIO CON", 100, C)
    pop_line(d, lt, 0.3, 540, 445, "423 JÓVENES", 150, Y)
    slide_line(d, lt, 0.55, 540, 565, "de 18 a 25 años (KU Leuven)", 46, C, kind="SemiBold", dy=25)
    # 10 personitas: más de 8 de cada 10 se encienden
    for k in range(10):
        row, col = divmod(k, 5)
        x, y = 220 + col * 160, 720 + row * 230
        p = back(prog(lt, 0.7 + k * 0.08, 0.25))
        if p <= 0.02: continue
        lit = k < 8 and lt > 1.8 + k * 0.06
        person(d, x, y, 170 * p, Y if lit else (70, 70, 70))
    pop_line(d, lt, 2.4, 540, 1270, "MÁS DE 8 DE CADA 10", 100, C)
    slide_line(d, lt, 2.6, 540, 1380, "hacen maratones de series", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1450, "Exelmans y Van den Bulck, J. Clin. Sleep Med., 2017", 32, G, kind="SemiBold", dy=20)

def eyes_bed(d, cx, cy, t, s=1.0):
    """Cama con alguien con los ojos bien abiertos."""
    rrect(d, cx - 330 * s, cy + 20 * s, cx + 330 * s, cy + 150 * s, 30, fill=(60, 60, 90))
    rrect(d, cx - 300 * s, cy - 60 * s, cx - 80 * s, cy + 40 * s, 40, fill=C)
    circle(d, cx - 190 * s, cy - 70 * s, 85 * s, fill=(230, 190, 150))
    for ex in (-225, -155):
        circle(d, cx + ex * s, cy - 85 * s, 24 * s, fill=C)
        circle(d, cx + ex * s + 4 * math.sin(t * 6) * s, cy - 85 * s, 11 * s, fill=K)
    rrect(d, cx - 120 * s, cy - 30 * s, cx + 330 * s, cy + 60 * s, 30, fill=(90, 90, 140))

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "LOS DE LAS MARATONES:", 95, C)
    stamp(d, lt, 0.4, 540, 450, 260, 105, "+98%", fill=R, ink=C, size=170)
    slide_line(d, lt, 0.8, 540, 600, "más chances de dormir mal", 52, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 1.0, 0.4))
    if e > 0.02:
        moon(d, 840, 780, 70 * e)
        eyes_bed(d, 540, 930, lt, 0.95 * e)
    pill(d, lt, 1.8, 540, 1190, 760, "MÁS CANSANCIO E INSOMNIO", fill=Y, ink=K, size=42, h=96)
    slide_line(d, lt, 2.2, 540, 1320, "y la cabeza sigue acelerada", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.35, 540, 1385, "cuando te acostás", 48, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 330, "EL CONSEJO:", 120, C)
    slide_line(d, lt, 0.25, 540, 470, "APAGÁ EL AUTOPLAY", 130, Y)
    q = 1 - ease_in_out(prog(lt, 0.7, 0.3))
    toggle_row(d, 110, 600, "Autoplay", q, w=860, h=170)
    slide_line(d, lt, 1.2, 540, 880, "y decidí cuántos capítulos", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.35, 540, 945, "ANTES de darle play", 50, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.9, 540, 1130, 860, "¿CUÁNTOS VISTE SEGUIDOS?", fill=R, ink=C, size=44, h=104)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer")
for k in range(5): ev(0.35 + k * 0.7, "tick", 0.3 if k % 2 else -0.3)
ev(0.25, "pop", -0.3); ev(0.55, "thump"); ev(1.4, "tap", 0.2)
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3); ev(4.5, "swipe"); ev(4.9, "pop", -0.2); ev(5.15, "pop", 0.2); ev(6.1, "pop"); ev(6.3, "stamp"); ev(6.6, "tap")
ev(8.1, "tap", -0.3); ev(8.3, "pop", 0.3)
for k in range(4): ev(8.6 + k * 0.45, "pop", -0.4 + k * 0.27)
ev(9.0, "toggle"); ev(10.4, "tap"); ev(10.55, "tap", 0.3)
ev(12.1, "tap"); ev(12.3, "thump"); ev(12.55, "tap", 0.3)
for k in range(10): ev(12.7 + k * 0.08, "pop", -0.4 + k * 0.08)
for k in range(8): ev(13.8 + k * 0.06, "click", 0.2 if k % 2 else -0.2)
ev(14.4, "pop"); ev(14.6, "tap"); ev(14.8, "tap", 0.3)
ev(16.1, "tap"); ev(16.2, "whoosh"); ev(16.4, "stamp"); ev(16.8, "tap"); ev(17.0, "shimmer"); ev(17.8, "pop"); ev(18.2, "tap"); ev(18.35, "tap", 0.3)
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.7, "toggle"); ev(21.2, "tap", -0.2); ev(21.35, "tap", 0.2); ev(21.9, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
