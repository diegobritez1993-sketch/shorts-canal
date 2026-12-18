"""Short 2026-12-18 20:00 — Chicos y pantallas: el celu de los adultos y los accidentes de los chicos
Fuente: Craig Palsson, "Smartphones and child injuries", Journal of Public Economics 156 (2017) 200-213
(resumen en IDEAS/RePEc y EconPapers; nota de Quartz 2014 sobre la versión de trabajo).
- De 2005 a 2012 las lesiones de chicos menores de 5 años en EE.UU. subieron 10%.
- Usó la llegada de la red 3G de AT&T como experimento: cuando un hospital tenía 3G en su zona,
  +5% de visitas a la guardia de chicos de 0 a 5 años; ningún aumento de 6 a 10 años.
- El efecto aparece en actividades donde la supervisión importa (plaza, intoxicaciones, deportes).
- Es un experimento natural con hospitales, no prueba cada caso individual.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Palsson, Journal of Public Economics, 2017"

def kid(d, cx, cy, s, col):
    """Chico chiquito (cabeza grande)."""
    circle(d, cx, cy - s * 0.32, s * 0.2, fill=col)
    rrect(d, cx - s * 0.2, cy - s * 0.1, cx + s * 0.2, cy + s * 0.25, s * 0.08, fill=col)
    d.line([S(cx - s * 0.1), S(cy + s * 0.2), S(cx - s * 0.14), S(cy + s * 0.48)], fill=col, width=int(S(s * 0.1)))
    d.line([S(cx + s * 0.1), S(cy + s * 0.2), S(cx + s * 0.14), S(cy + s * 0.48)], fill=col, width=int(S(s * 0.1)))

def swing(d, cx, top, s, ang, col=C):
    """Hamaca con un chico; ang en radianes."""
    d.line([S(cx - s * 0.7), S(top + s * 1.25), S(cx - s * 0.5), S(top)], fill=G, width=S(16))
    d.line([S(cx + s * 0.7), S(top + s * 1.25), S(cx + s * 0.5), S(top)], fill=G, width=S(16))
    d.line([S(cx - s * 0.55), S(top), S(cx + s * 0.55), S(top)], fill=G, width=S(18))
    L = s * 0.8
    bx, by = cx + math.sin(ang) * L, top + math.cos(ang) * L
    d.line([S(cx), S(top), S(bx), S(by)], fill=C, width=S(6))
    rrect(d, bx - s * 0.18, by - 6, bx + s * 0.18, by + 14, 6, fill=Y)
    kid(d, bx, by - s * 0.16, s * 0.42, col)

def b1(d, t):
    e = back(prog(t, 0, 0.4))
    if e > 0.02:
        swing(d, 330, 230, 380 * e, math.sin(t * 3.2) * 0.3, col=C)
        phone(d, 790, 470, 190 * e, 340 * e, buzz=clamp(t - 0.8) * (1 - clamp(t - 1.6)), t=t)
        if e > 0.9:
            heart(d, 790, 470, 70, R)
    pop_line(d, t, 0.15, 540, 900, "¿MIRÁS EL CELU", 150, C)
    pop_line(d, t, 0.45, 540, 1080, "EN LA PLAZA?", 170, Y)
    slide_line(d, t, 1.3, 540, 1240, "un estudio lo relacionó con más", 44, C, kind="SemiBold", dy=25)
    slide_line(d, t, 1.45, 540, 1305, "chicos en la guardia", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 260, "LESIONES EN", 130, C)
    slide_line(d, lt, 0.2, 540, 390, "MENORES DE 5", 130, Y)
    slide_line(d, lt, 0.4, 540, 490, "en EE.UU.", 44, C, kind="SemiBold", dy=20)
    # línea que sube 2005 -> 2012
    x0, x1, yb = 160, 920, 1050
    d.line([S(x0), S(yb), S(x1), S(yb)], fill=G, width=S(6))
    p = ease_in_out(prog(lt, 0.6, 1.6))
    pts = []
    for k in range(8):
        fx = k / 7
        if fx > p: break
        pts.append((S(lerp(x0, x1, fx)), S(yb - 120 - 260 * fx + 20 * math.sin(k * 1.7))))
    if len(pts) > 1:
        d.line(pts, fill=Y, width=S(14), joint="curve")
        circle(d, pts[-1][0] / SS, pts[-1][1] / SS, 18, fill=Y)
    if lt > 0.6: text_c(d, x0 + 20, yb + 60, "2005", "Black", 44, C)
    if lt > 2.0: text_c(d, x1 - 20, yb + 60, "2012", "Black", 44, C)
    stamp(d, lt, 2.3, 540, 1300, 230, 110, "+10%", fill=R, ink=C, size=170)
    slide_line(d, lt, 2.8, 540, 1480, SRC, 30, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 260, "LLEGÓ EL 3G", 150, C)
    slide_line(d, lt, 0.25, 540, 380, "internet en el celu, en todas partes", 44, C, kind="SemiBold", dy=20)
    # grilla de ciudades que se van "prendiendo"
    order = [5, 12, 2, 9, 0, 14, 7, 3, 10, 1, 13, 6, 11, 4, 8]
    for i in range(15):
        r, c = divmod(i, 5)
        x, y = 220 + c * 160, 580 + r * 170
        on = lt > 0.5 + order.index(i) * 0.1
        q = back(prog(lt, 0.5 + order.index(i) * 0.1, 0.25)) if on else 0
        circle(d, x, y, 46, fill=K2)
        if q > 0.02:
            circle(d, x, y, 46 * q, fill=Y)
            if q > 0.8: text_c(d, x, y, "3G", "Black", 30, K, bg=Y)
    slide_line(d, lt, 2.2, 540, 1150, "compararon hospitales", 52, C, kind="Bold", dy=20)
    slide_line(d, lt, 2.4, 540, 1230, "antes y después del 3G", 52, Y, kind="Bold", dy=20)
    slide_line(d, lt, 2.7, 540, 1340, SRC, 30, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 260, "VISITAS A LA GUARDIA", 112, C)
    slide_line(d, lt, 0.25, 540, 370, "cuando llegaba el 3G a la zona", 44, C, kind="SemiBold", dy=20)
    for cx, lab, t0 in [(290, "0 A 5 AÑOS", 0.5), (790, "6 A 10 AÑOS", 0.9)]:
        p = back(prog(lt, t0, 0.35))
        if p > 0.02:
            rrect(d, cx - 220 * p, 480, cx + 220 * p, 1180, 46, fill=K2)
            if p > 0.8:
                kid(d, cx, 690, 260 if cx < 500 else 330, C if cx < 500 else G)
                text_c(d, cx, 920, lab, "Black", 46, C, bg=K2)
    stamp(d, lt, 1.6, 290, 1060, 150, 80, "+5%", fill=R, ink=C, size=120)
    p = ease_out(prog(lt, 2.1, 0.3))
    if p > 0:
        pill(d, lt, 2.1, 790, 1060, 360, "SIN CAMBIO", fill=(70, 70, 70), ink=C, size=40, h=90)
    slide_line(d, lt, 2.6, 540, 1320, "los más chicos, los que más hay que mirar", 42, Y, kind="Bold", dy=20)
    slide_line(d, lt, 2.8, 540, 1420, SRC, 30, G, kind="SemiBold", dy=15)

def slide_icon(d, cx, cy, s):
    """Tobogán."""
    d.line([S(cx - s * 0.35), S(cy + s * 0.45), S(cx - s * 0.35), S(cy - s * 0.4)], fill=C, width=S(14))
    for k in range(4):
        yy = cy + s * 0.35 - k * s * 0.22
        d.line([S(cx - s * 0.45), S(yy), S(cx - s * 0.25), S(yy)], fill=C, width=S(8))
    d.line([S(cx - s * 0.35), S(cy - s * 0.4), S(cx + s * 0.45), S(cy + s * 0.4)], fill=Y, width=S(26))

def bottle(d, cx, cy, s):
    rrect(d, cx - s * 0.12, cy - s * 0.48, cx + s * 0.12, cy - s * 0.32, 6, fill=R)
    rrect(d, cx - s * 0.28, cy - s * 0.34, cx + s * 0.28, cy + s * 0.45, s * 0.1, fill=C)
    rrect(d, cx - s * 0.2, cy - s * 0.05, cx + s * 0.2, cy + s * 0.25, 8, fill=R)
    text_c(d, cx, cy + s * 0.1, "!", "A", int(s * 0.28), C, bg=R)

def ball(d, cx, cy, s, t):
    circle(d, cx, cy, s * 0.4, fill=C)
    a = t * 2
    for k in range(3):
        ang = a + k * math.tau / 3
        circle(d, cx + math.cos(ang) * s * 0.2, cy + math.sin(ang) * s * 0.2, s * 0.09, fill=K)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 260, "DONDE MÁS", 140, C)
    slide_line(d, lt, 0.2, 540, 400, "HAY QUE MIRAR", 140, Y)
    items = [(220, "plaza", 0.6, slide_icon), (540, "remedios y", 1.0, bottle), (860, "deportes", 1.4, ball)]
    for cx, lab, t0, fn in items:
        p = back(prog(lt, t0, 0.35))
        if p > 0.02:
            circle(d, cx, 680, 140 * p, fill=K2)
            if p > 0.8:
                if fn is ball: fn(d, cx, 680, 200, t)
                else: fn(d, cx, 680, 200)
                text_c(d, cx, 880, lab, "Bold", 42, C)
                if cx == 540: text_c(d, cx, 930, "productos tóxicos", "Bold", 34, C)
    slide_line(d, lt, 2.1, 540, 1080, "ahí subieron las lesiones", 50, C, kind="Bold", dy=20)
    slide_line(d, lt, 2.4, 540, 1180, "no es culpa de nadie: un segundo alcanza", 42, Y, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1290, SRC, 30, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 290, "EN LA PLAZA,", 150, C)
    slide_line(d, lt, 0.25, 540, 450, "CELU AL BOLSILLO", 140, Y)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        # bolsillo
        rrect(d, 540 - 200 * e, 620, 540 + 200 * e, 900, 40, fill=K2, outline=C, width=6)
        dy = lerp(-200, 30, ease_in_out(prog(lt, 0.9, 0.6)))
        phone(d, 540, 700 + dy, 130, 230, buzz=0)
        rrect(d, 540 - 200 * e, 760, 540 + 200 * e, 900, 30, fill=K2, outline=C, width=6)
    slide_line(d, lt, 1.4, 540, 990, "y si tenés que contestar, que lo mire otro adulto", 38, C, kind="SemiBold", dy=20)
    pill(d, lt, 1.8, 540, 1140, 760, "¿VOS LO MIRÁS? SÍ O NO", fill=Y, ink=K, size=48, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "whoosh"); ev(0.15, "pop", -0.3); ev(0.45, "thump"); ev(0.8, "buzz", 0.4); ev(1.3, "tap"); ev(1.45, "tap")
ev(4.05, "tap"); ev(4.2, "pop"); ev(4.4, "tap")
for k in range(14): ev(4.6 + k * 0.11, "tick", -0.3 + k * 0.045)
ev(6.1, "whoosh"); ev(6.3, "stamp"); ev(6.8, "tap")
ev(8.05, "tap"); ev(8.25, "tap")
for k in range(15): ev(8.5 + k * 0.1, "pop" if k % 3 == 0 else "click", -0.5 + (k % 5) * 0.25)
ev(10.2, "tap"); ev(10.4, "tap"); ev(10.7, "click")
ev(12.05, "tap"); ev(12.25, "tap"); ev(12.5, "pop", -0.4); ev(12.9, "pop", 0.4); ev(13.4, "whoosh"); ev(13.6, "stamp"); ev(14.1, "toggle"); ev(14.6, "tap"); ev(14.8, "click")
ev(16.05, "tap"); ev(16.2, "pop"); ev(16.6, "pop", -0.4); ev(17.0, "pop"); ev(17.4, "pop", 0.4); ev(18.1, "tap"); ev(18.4, "tap"); ev(18.7, "click")
ev(20.05, "tap"); ev(20.25, "pop"); ev(20.5, "pop"); ev(20.9, "rustle"); ev(21.5, "thump"); ev(21.4, "tap"); ev(21.8, "pop")

if __name__ == "__main__":
    main(BEATS_EP)
