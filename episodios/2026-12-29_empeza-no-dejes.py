"""Short 2026-12-29 15:00 — Curiosidades y hábitos.
¿Tu propósito 2027 empieza con "dejar de"? Metas de acercamiento vs. de evitación.
Fuente: Oscarsson, Carlbring, Andersson y Rozental, "A large-scale experiment on New Year's resolutions:
Approach-oriented goals are more successful than avoidance-oriented goals", PLOS ONE 2020 (PMC7725288;
Universidad de Estocolmo y Linköping). 1.066 personas, seguidas 1 año; 55% se consideró exitoso;
acercamiento 58,9% vs. evitación 47,1%; propósitos más comunes: salud física 33%, bajar de peso 20%, comer mejor 13%.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Oscarsson et al., PLOS ONE 2020 (Univ. de Estocolmo)"

def calendar(d, cx, cy, s, top="ENERO", num="1", col=C, head=R):
    """Hoja de calendario: cabecera roja, número grande, dos anillos."""
    w, h = s, s * 1.05
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, s * 0.1, fill=col)
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + h * 0.28, s * 0.1, fill=head)
    d.rectangle([S(cx - w / 2), S(cy - h / 2 + h * 0.16), S(cx + w / 2), S(cy - h / 2 + h * 0.28)], fill=head)
    text_c(d, cx, cy - h / 2 + h * 0.15, top, "Black", s * 0.13, C, bg=head)
    text_c(d, cx, cy + h * 0.13, num, "A", s * 0.55, K, bg=col)
    for sx in (-0.25, 0.25):
        rrect(d, cx + sx * w - s * 0.035, cy - h / 2 - s * 0.08, cx + sx * w + s * 0.035, cy - h / 2 + s * 0.06, s * 0.03, fill=(90, 90, 90))

def bar_row(d, lt, t0, y, label, pct, col):
    p = ease_out(prog(lt, t0, 0.8))
    if p <= 0: return
    text_l(d, 110, y - 52, label, "Bold", 44, C)
    rrect(d, 110, y - 18, 970, y + 38, 28, fill=K2)
    full = 860 * pct / 33.0 * 0.78
    rrect(d, 110, y - 18, 110 + max(56, full * p), y + 38, 28, fill=col)
    text_l(d, 130 + max(56, full * p), y + 10, f"{int(round(pct * p))}%", "A", 64, col)

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    if e > 0.02:
        calendar(d, 540, 470, 360 * e, num="1")
    pop_line(d, t, 0.35, 540, 860, "¿TU PROPÓSITO 2027", 120, C)
    pop_line(d, t, 0.65, 540, 1010, "EMPIEZA CON", 120, C)
    sx, sy = shake(t, 1.25, 0.35, 14)
    pop_line(d, t, 1.0, 540 + sx, 1185 + sy, "\"DEJAR DE...\"?", 170, R)
    slide_line(d, t, 1.9, 540, 1360, "ojo: así es más fácil fallar", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "SIGUIERON A", 120, C)
    n = 1066 * ease_out(prog(lt, 0.3, 1.2))
    if lt > 0.3:
        text_c(d, 540, 500, fmt_num(n), "A", 260, Y)
    pop_line(d, lt, 1.0, 540, 700, "PERSONAS", 130, C)
    # 3 filas de personitas que aparecen
    for k in range(18):
        p = back(prog(lt, 0.4 + k * 0.05, 0.3))
        if p > 0.02:
            row, colm = divmod(k, 6)
            person(d, 215 + colm * 130, 900 + row * 150, 120 * p, Y if (k % 6) < 3 else C)
    pill(d, lt, 2.2, 540, 1420, 760, "DURANTE 1 AÑO ENTERO", fill=Y, ink=K, size=46, h=100)
    slide_line(d, lt, 2.6, 540, 1530, "con su propósito de año nuevo", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1600, SRC, 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "LOS PROPÓSITOS", 120, C)
    pop_line(d, lt, 0.3, 540, 430, "MÁS COMUNES", 140, Y)
    bar_row(d, lt, 0.7, 700, "salud física", 33, Y)
    bar_row(d, lt, 1.2, 900, "bajar de peso", 20, C)
    bar_row(d, lt, 1.7, 1100, "comer mejor", 13, C)
    slide_line(d, lt, 2.4, 540, 1300, "cuerpo y comida, arriba de todo", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1370, "% del propósito principal", 34, G, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1420, SRC, 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "¿QUIÉN CUMPLIÓ?", 140, C)
    slide_line(d, lt, 0.3, 540, 410, "se sintieron exitosos al año", 46, C, kind="SemiBold", dy=25)
    for i, (cx, lab, frac, txt, col, t0) in enumerate([(290, "\"EMPEZAR A...\"", 0.589, "58,9%", Y, 0.5), (790, "\"DEJAR DE...\"", 0.471, "47,1%", R, 1.1)]):
        e = back(prog(lt, t0, 0.4))
        if e > 0.02:
            fr = frac * ease_out(prog(lt, t0 + 0.1, 1.0))
            donut(d, cx, 760, 200 * e, fr, "", col=col)
            text_c(d, cx, 760, txt if lt > t0 + 0.9 else f"{fr * 100:.0f}%", "A", 92 * e, C)
        pop_line(d, lt, t0 + 0.2, cx, 1040, lab, 72, col)
    stamp(d, lt, 2.4, 540, 1260, 330, 85, "GANA EMPEZAR", fill=Y, ink=K, size=110)
    slide_line(d, lt, 2.8, 540, 1420, SRC, 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "DALE LA VUELTA", 140, C)
    # antes: tachado
    pop_line(d, lt, 0.4, 540, 600, "DEJAR EL AZÚCAR", 120, R)
    p = ease_out(prog(lt, 1.0, 0.35))
    if p > 0:
        d.line([S(110), S(605), S(lerp(110, 970, p)), S(605)], fill=C, width=S(14))
    # flecha hacia abajo
    a = ease_out(prog(lt, 1.4, 0.35))
    if a > 0:
        y0, y1 = 720, 720 + 180 * a
        d.line([S(540), S(y0), S(540), S(y1)], fill=Y, width=S(22))
        d.polygon([(S(480), S(y1 - 10)), (S(600), S(y1 - 10)), (S(540), S(y1 + 60))], fill=Y)
    pop_line(d, lt, 1.9, 540, 1090, "SUMAR FRUTA", 150, Y)
    pop_line(d, lt, 2.1, 540, 1240, "EN LA MERIENDA", 100, Y)
    slide_line(d, lt, 2.6, 540, 1390, "cambiá lo que sacás por lo que sumás", 46, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 380, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 520, "NO \"DEJES\"", 140, R)
    pop_line(d, lt, 0.6, 540, 700, "EMPEZÁ ALGO", 160, Y)
    e = back(prog(lt, 1.0, 0.4))
    if e > 0.02:
        calendar(d, 540, 990, 230 * e, top="2027", num="1", head=Y)
    pill(d, lt, 1.6, 540, 1290, 880, "¿Y VOS QUÉ VAS A EMPEZAR?", fill=C, ink=K, size=46, h=110)
    slide_line(d, lt, 2.0, 540, 1410, "contalo en los comentarios", 44, C, kind="SemiBold", dy=25)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
# b1
ev(0.0, "shimmer"); ev(0.1, "pop"); ev(0.35, "pop", -0.3); ev(0.65, "pop", 0.3); ev(1.0, "pop"); ev(1.25, "thump"); ev(1.9, "tap")
# b2
ev(4.1, "tap")
for k in range(10): ev(4.3 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
for k in range(0, 18, 3): ev(4.4 + k * 0.05, "click", -0.4 + k * 0.05)
ev(5.0, "pop"); ev(6.2, "pop"); ev(6.6, "tap"); ev(6.8, "tap", 0.3)
# b3
ev(8.1, "tap"); ev(8.3, "pop"); ev(8.7, "swipe", -0.3); ev(9.2, "swipe", 0); ev(9.7, "swipe", 0.3); ev(10.4, "tap"); ev(10.6, "tap", 0.3)
# b4
ev(12.1, "pop"); ev(12.3, "tap")
for k in range(7): ev(12.6 + k * 0.13, "tick", -0.4)
ev(12.7, "pop", -0.4)
for k in range(7): ev(13.2 + k * 0.13, "tick", 0.4)
ev(13.3, "pop", 0.4); ev(14.4, "stamp"); ev(14.8, "tap")
# b5
ev(16.1, "pop"); ev(16.4, "pop", -0.2); ev(17.0, "swipe", 0.4); ev(17.4, "whoosh"); ev(17.9, "pop"); ev(18.0, "thump"); ev(18.1, "pop", 0.2); ev(18.6, "tap")
# b6
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.6, "thump"); ev(21.0, "pop"); ev(21.6, "ding"); ev(22.0, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
