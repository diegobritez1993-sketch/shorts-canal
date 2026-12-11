"""Short 2026-12-11 15:00 — Curiosidades y hábitos: ¿sos bueno haciendo 2 cosas a la vez? (supertaskers).

Fuente:
- Watson y Strayer, "Supertaskers: Profiles in extraordinary multitasking ability", Psychonomic Bulletin & Review, 2010
  (PubMed 20702865): 200 personas en un simulador de manejo de alta fidelidad, solo manejando y manejando + tarea
  auditiva exigente (recordar palabras y resolver cuentas por teléfono). 2,5% no mostró ninguna caída de rendimiento;
  la gran mayoría empeoró.
- Comunicado Univ. de Utah / Live Science (2010): con el teléfono, frenaban ~20% más lento, ~30% más distancia al auto
  de adelante, memoria −11%, cuentas −3%.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def ball(d, cx, cy, r, col):
    circle(d, cx, cy, r, fill=col)
    circle(d, cx - r * 0.3, cy - r * 0.3, r * 0.25, fill=mix(col, C, 0.6))

def wheel(d, cx, cy, r, rot=0.0, col=C):
    circle(d, cx, cy, r, outline=col, width=30)
    circle(d, cx, cy, r * 0.22, fill=col)
    for a in (90, 210, 330):
        ang = math.radians(a + rot)
        d.line([S(cx), S(cy), S(cx + math.cos(ang) * r), S(cy + math.sin(ang) * r)], fill=col, width=S(26))

def road(d, t, y0, y1):
    """Ruta en perspectiva con líneas que avanzan."""
    d.polygon([(S(470), S(y0)), (S(610), S(y0)), (S(1000), S(y1)), (S(80), S(y1))], fill=(40, 40, 40))
    for k in range(6):
        f = ((k / 6) + t * 0.9) % 1.0
        f2 = f * f
        y = lerp(y0, y1, f2)
        h = 10 + 60 * f2
        w = 6 + 18 * f2
        rrect(d, 540 - w, y, 540 + w, min(y1, y + h), 4, fill=Y)

def b1(d, t):
    # malabares: 3 pelotitas, la tercera se cae
    for k in range(3):
        ph = t * 3.2 + k * math.tau / 3
        e = back(prog(t, 0.0 + k * 0.1, 0.3))
        if e <= 0.02: continue
        x = 540 + math.cos(ph) * 220
        y = 560 - abs(math.sin(ph)) * 260
        if k == 2 and t > 2.4:
            fall = (t - 2.4)
            x = 540 + math.cos(2.4 * 3.2 + k * math.tau / 3) * 220
            y = min(820, 560 + fall * fall * 900)
        ball(d, x, y, 60 * e, [Y, C, R][k])
    pop_line(d, t, 0.2, 540, 1000, "¿HACÉS 2 COSAS", 140, C)
    pop_line(d, t, 0.5, 540, 1160, "A LA VEZ?", 170, Y)
    slide_line(d, t, 1.3, 540, 1330, "casi nadie puede (de verdad)", 54, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "EXPERIMENTO CON", 110, C)
    pop_line(d, lt, 0.35, 540, 450, "200 PERSONAS", 160, Y)
    slide_line(d, lt, 0.6, 540, 580, "en un simulador de manejo", 50, C, kind="SemiBold", dy=25)
    e = ease_out(prog(lt, 0.7, 0.4))
    if e > 0.02:
        road(d, lt, 700, 1180)
        wheel(d, 540, 1180 + (1 - e) * 300, 230, rot=math.sin(lt * 2) * 12)
    slide_line(d, lt, 1.6, 540, 1500, "Watson y Strayer, Univ. de Utah, Psychon. Bull. Rev., 2010", 30, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "PRIMERO: SOLO MANEJAR", 100, C)
    slide_line(d, lt, 0.8, 540, 420, "DESPUÉS + TELÉFONO", 110, Y)
    e = back(prog(lt, 0.2, 0.35))
    if e > 0.02:
        wheel(d, 330, 760, 170 * e, rot=math.sin(lt * 2) * 10)
    p = back(prog(lt, 0.9, 0.35))
    if p > 0.02:
        text_c(d, 560, 760, "+", "A", 140 * p, C)
        phone(d, 790, 760, 190 * p, 340 * p, buzz=1.0 if lt > 1.2 else 0.0, t=lt)
    slide_line(d, lt, 1.6, 540, 1060, "una charla donde tenían que", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.75, 540, 1125, "recordar palabras y hacer cuentas", 50, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.4, 540, 1300, 640, "2 TAREAS A LA VEZ", fill=R, ink=C, size=48, h=104)

def bar_row(d, lt, t0, y, label, frac, val, col):
    p = ease_out(prog(lt, t0, 0.6))
    if p <= 0: return
    text_l(d, 110, y - 55, label, "Bold", 44, C)
    rrect(d, 110, y, 970, y + 70, 35, fill=K2)
    w = 860 * frac * p
    if w > 70: rrect(d, 110, y, 110 + w, y + 70, 35, fill=col)
    if p > 0.6:
        text_c(d, 110 + max(w, 70) - 100, y + 35, val, "A", 56, K if w > 200 else C, bg=col if w > 200 else K2)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "LA MAYORÍA", 120, C)
    sx, sy = shake(lt, 0.45, 0.3, 12)
    pop_line(d, lt, 0.35, 540 + sx, 440 + sy, "EMPEORÓ", 170, R)
    bar_row(d, lt, 0.9, 680, "frenaban más lento", 0.62, "+20%", Y)
    bar_row(d, lt, 1.5, 900, "más distancia con el de adelante", 0.78, "+30%", Y)
    bar_row(d, lt, 2.1, 1120, "recordaban menos palabras", 0.45, "−11%", R)
    slide_line(d, lt, 2.8, 540, 1300, "(valores aproximados, Univ. de Utah, 2010)", 30, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "PERO HUBO UNOS POCOS:", 92, C)
    stamp(d, lt, 0.4, 540, 420, 250, 100, "2,5%", fill=Y, ink=K, size=160)
    # 40 personitas: 1 se enciende
    for k in range(40):
        row, col = divmod(k, 8)
        x, y = 150 + col * 112, 620 + row * 132
        p = back(prog(lt, 0.6 + k * 0.02, 0.2))
        if p <= 0.02: continue
        lit = (k == 27) and lt > 1.7
        person(d, x, y, 110 * p * (1.25 if lit else 1), Y if lit else (75, 75, 75))
    pop_line(d, lt, 1.9, 540, 1330, "1 DE CADA 40", 120, Y)
    slide_line(d, lt, 2.2, 540, 1450, "no empeoró en NADA:", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.35, 540, 1515, "los llamaron “supertaskers”", 50, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    slide_line(d, lt, 0.1, 540, 330, "EL CONSEJO:", 120, C)
    slide_line(d, lt, 0.25, 540, 470, "UNA COSA A LA VEZ", 130, Y)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        phone(d, 540, 730, 170 * e, 300 * e)
        ban(d, 540, 730, 200 * e, ease_out(prog(lt, 0.8, 0.3)))
    slide_line(d, lt, 1.1, 540, 1000, "y el celu, lejos cuando manejás", 50, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.8, 540, 1180, 860, "¿VOS SERÍAS 1 DE 40?", fill=R, ink=C, size=50, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer")
for k in range(3): ev(0.05 + k * 0.1, "pop", -0.3 + k * 0.3)
ev(0.2, "pop", -0.2); ev(0.5, "thump"); ev(1.3, "tap", 0.2); ev(2.6, "thump", 0.3)
ev(4.1, "tap"); ev(4.35, "pop"); ev(4.4, "thump"); ev(4.6, "tap", 0.3); ev(4.7, "whoosh"); ev(5.6, "tap", -0.2)
ev(8.1, "tap"); ev(8.2, "pop", -0.4); ev(8.8, "tap", 0.3); ev(8.9, "pop", 0.4); ev(9.2, "buzz", 0.4)
ev(9.6, "tap", -0.2); ev(9.75, "tap", 0.2); ev(10.4, "pop")
ev(12.1, "tap"); ev(12.35, "thump"); ev(12.4, "stamp")
for k in range(3): ev(12.9 + k * 0.6, "swipe", -0.3 + k * 0.3)
ev(14.8, "tap", 0.2)
ev(16.1, "tap"); ev(16.4, "stamp")
for k in range(40):
    if k % 4 == 0: ev(16.6 + k * 0.02, "click", -0.4 + k * 0.02)
ev(17.7, "shimmer"); ev(17.9, "thump"); ev(18.2, "tap"); ev(18.35, "tap", 0.3)
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.5, "pop"); ev(20.8, "swipe"); ev(21.1, "tap"); ev(21.8, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
