"""Short 2026-12-27 20:00 — Mente y emociones.
Caminatas de asombro ("awe walks"): 15 minutos por semana buscando algo que te asombre.
Fuente: Sturm et al., Emotion, sept. 2020 (UCSF News 21/09/2020).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Sturm et al., revista Emotion 2020 (UCSF)"

def tree(d, cx, base, s, col, trunk=C):
    d.rectangle([S(cx - s * 0.06), S(base - s * 0.45), S(cx + s * 0.06), S(base)], fill=trunk)
    for k, (dy, r) in enumerate(((0.62, 0.3), (0.85, 0.25), (1.05, 0.18))):
        d.polygon([(S(cx - s * r * 1.5), S(base - s * (dy - 0.25))), (S(cx + s * r * 1.5), S(base - s * (dy - 0.25))),
                   (S(cx), S(base - s * (dy + 0.25)))], fill=col)

def mountains(d, y, p, col1, col2):
    h = 1 - ease_out(p)
    d.polygon([(S(60), S(y)), (S(420), S(y - 460 + 460 * h)), (S(780), S(y))], fill=col1)
    d.polygon([(S(400), S(y)), (S(760), S(y - 360 + 360 * h)), (S(1060), S(y))], fill=col2)
    if p > 0.6:
        a = clamp((p - 0.6) * 2.5)
        d.polygon([(S(420), S(y - 460)), (S(370), S(y - 400)), (S(470), S(y - 400))], fill=mix(col1, C, a))

def selfie(d, cx, cy, w, h, k, alpha):
    """Marco de celu con selfie: k 0..1 = persona grande → chica con paisaje."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    rrect(d, x0, y0, x1, y1, w * 0.12, fill=K2, outline=mix(K, C, alpha), width=6)
    # paisaje que aparece
    if k > 0.05:
        g = mix(K2, Y, 0.35 * k)
        d.polygon([(S(x0 + 12), S(y1 - h * 0.25)), (S(cx - w * 0.1), S(y1 - h * 0.25 - h * 0.35 * k)), (S(cx + w * 0.25), S(y1 - h * 0.25))], fill=g)
        sun(d, x1 - w * 0.25, y0 + h * 0.2, w * 0.07 * k, 0, col=mix(K2, Y, k))
    rrect(d, x0 + 12, y1 - h * 0.25, x1 - 12, y1 - 12, 10, fill=mix(K2, (60, 60, 60), 1))
    s = h * lerp(0.72, 0.38, k)
    person(d, cx - w * 0.05 * k, y1 - 12 - s * 0.62, s, mix(K, C, alpha))
    # sonrisa en la cara
    fy = y1 - 12 - s * 0.62 - s * 0.28
    fr = s * 0.18
    wsm = lerp(0.35, 0.75, k)
    d.arc([S(cx - w * 0.05 * k - fr * wsm), S(fy - fr * 0.3), S(cx - w * 0.05 * k + fr * wsm), S(fy + fr * 0.55)], 20, 160,
          fill=K, width=int(S(max(3, s * 0.02))))

def b1(d, t):
    stars(d, t)
    e = ease_out(prog(t, 0.0, 0.9))
    mountains(d, 760, e, (70, 70, 70), (45, 45, 45))
    pop_line(d, t, 0.1, 540, 950, "¿HACE CUÁNTO", 150, C)
    pop_line(d, t, 0.45, 540, 1110, "ALGO TE DEJÓ", 150, C)
    pop_line(d, t, 0.9, 540, 1280, "CON LA BOCA ABIERTA?", 120, Y)
    slide_line(d, t, 1.8, 540, 1430, "eso se llama asombro, y te hace bien", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "LO PROBARON CON", 110, C)
    n = 52 * ease_out(prog(lt, 0.3, 0.9))
    if lt > 0.3: text_c(d, 540, 450, fmt_num(n), "A", 220, Y)
    pop_line(d, lt, 0.5, 540, 630, "ADULTOS MAYORES", 120, C)
    slide_line(d, lt, 0.8, 540, 740, "sanos, de un estudio de la Univ. de California", 40, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 1.0, 0.35))
    if e > 0.02:
        clock(d, 330, 1060, 190 * e, prog(lt, 1.2, 1.8), turns=1, fill_deg=90)
    for i, (big, small) in enumerate((("15 MIN", "de caminata por semana"), ("8 SEMANAS", "seguidas"))):
        p = prog(lt, 1.4 + i * 0.5, 0.35)
        if p <= 0: continue
        x = lerp(1200, 590, ease_out(p))
        y = 960 + i * 200
        text_l(d, x, y, big, "A", 100, Y if i == 0 else C)
        text_l(d, x, y + 75, small, "SemiBold", 36, C)
    slide_line(d, lt, 2.8, 540, 1420, SRC, 34, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "A LA MITAD LE PIDIERON", 105, C)
    pop_line(d, lt, 0.35, 540, 420, "BUSCAR ASOMBRO", 140, Y)
    for i, (x, s) in enumerate(((220, 260), (540, 420), (860, 300))):
        g = ease_out(prog(lt, 0.6 + i * 0.2, 0.6))
        if g > 0.02:
            tree(d, x, 1080, s * g, mix(K, Y if i == 1 else C, 0.9 if i == 1 else 0.55))
    d.line([S(60), S(1080), S(1020), S(1080)], fill=(70, 70, 70), width=S(6))
    rnd = random.Random(4)
    for k in range(7):
        p = prog(lt, 1.4 + k * 0.12, 0.6)
        if 0 < p < 1:
            x = rnd.uniform(150, 930); y = rnd.uniform(560, 900)
            circle(d, x, y - 40 * p, 10 + 18 * p, outline=mix(K, Y, 1 - p), width=5)
    slide_line(d, lt, 1.6, 540, 1210, "un árbol enorme, el cielo, un detalle nuevo", 42, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.1, 540, 1340, 760, "EL OTRO GRUPO, SOLO CAMINÓ", fill=(60, 60, 60), ink=C, size=40, h=96)
    slide_line(d, lt, 2.7, 540, 1480, SRC, 34, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "SUS SELFIES", 140, C)
    slide_line(d, lt, 0.3, 540, 420, "CAMBIARON", 150, Y)
    labs = ("INICIO", "MITAD", "FINAL")
    for i in range(3):
        p = back(prog(lt, 0.5 + i * 0.45, 0.35))
        if p <= 0.02: continue
        cx = 220 + i * 320
        selfie(d, cx, 860, 260 * p, 470 * p, i / 2.0, 1.0)
        text_c(d, cx, 1150, labs[i], "Black", 36, G)
    slide_line(d, lt, 2.0, 540, 1270, "cada vez salían más chiquitos y con más paisaje", 40, C, kind="SemiBold", dy=20)
    pill(d, lt, 2.4, 540, 1400, 680, "Y CON MÁS SONRISA", fill=Y, ink=K, size=44, h=100)
    slide_line(d, lt, 2.8, 540, 1530, SRC, 34, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    stamp(d, lt, 0.25, 540, 360, 400, 120, "MENOS ESTRÉS", fill=Y, ink=K, size=140)
    e = back(prog(lt, 0.7, 0.4))
    if e > 0.02:
        heart(d, 540, 780, 300 * e, R)
    for i, (txt, x) in enumerate((("+ GRATITUD", 290), ("+ COMPASIÓN", 790))):
        p = back(prog(lt, 1.1 + i * 0.3, 0.35))
        if p > 0.02:
            rrect(d, x - 210 * p, 1020 - 55 * p, x + 210 * p, 1020 + 55 * p, 55 * p, fill=K2, outline=Y, width=4)
            text_c(d, x, 1020, txt, "Black", 44, C, scale=p, bg=K2)
    slide_line(d, lt, 1.9, 540, 1180, "el grupo que solo caminó no tuvo cambios claros", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.2, 540, 1240, "en cómo se sentía (y eso que caminó más)", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1360, SRC, 34, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    stars(d, lt + 20)
    slide_line(d, lt, 0.1, 540, 320, "ESTA SEMANA,", 140, C)
    slide_line(d, lt, 0.3, 540, 480, "MIRÁ PARA ARRIBA", 125, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        moon(d, 540, 730, 110 * e)
    slide_line(d, lt, 0.9, 540, 930, "15 minutos buscando algo que te asombre", 42, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.5, 540, 1110, "¿QUÉ TE ASOMBRÓ", 130, C)
    pop_line(d, lt, 1.75, 540, 1260, "ÚLTIMAMENTE?", 150, Y)
    slide_line(d, lt, 2.2, 540, 1400, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.1, "pop", -0.3); ev(0.45, "pop", 0.3); ev(0.9, "thump"); ev(1.8, "tap")
ev(4.1, "tap")
for k in range(7): ev(4.3 + k * 0.13, "tick", 0.3 if k % 2 else -0.3)
ev(4.5, "pop"); ev(4.8, "tap"); ev(5.0, "pop")
for k in range(10): ev(5.2 + k * 0.18, "tick", 0.2)
ev(5.4, "swipe", 0.4); ev(5.9, "swipe", 0.4)
ev(8.1, "tap"); ev(8.35, "pop"); ev(8.6, "rustle", -0.4); ev(8.8, "rustle"); ev(9.0, "rustle", 0.4); ev(9.4, "shimmer"); ev(9.6, "tap"); ev(10.1, "click")
ev(12.1, "tap"); ev(12.3, "pop"); ev(12.5, "click", -0.4); ev(12.95, "click"); ev(13.4, "click", 0.4); ev(14.0, "tap"); ev(14.4, "ding")
ev(16.05, "whoosh"); ev(16.25, "stamp"); ev(16.7, "pop"); ev(17.1, "pop", -0.4); ev(17.4, "pop", 0.4); ev(17.9, "tap"); ev(18.2, "tap")
ev(20.0, "shimmer"); ev(20.1, "tap"); ev(20.3, "tap"); ev(20.4, "pop"); ev(20.9, "tap"); ev(21.5, "pop"); ev(21.75, "ding"); ev(22.2, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
