"""Short 2026-12-18 15:00 — Cómo te enganchan las apps: tu batería y la tarifa dinámica
Fuente: Keith Chen (economista de UCLA y jefe de investigación económica de Uber) en NPR, Hidden Brain,
"This Is Your Brain On Uber", 17/05/2016 (transcripción NPR; Quartz mayo 2016).
- El nivel de batería es "uno de los predictores más fuertes" de si aceptás pagar la tarifa dinámica.
- Con menos de ~5% de batería (ícono rojo) la gente piensa "mejor me voy a casa".
- "Absolutamente no usamos eso para subirte la tarifa".
- Más gente acepta un viaje a x2,1 que a x2,0; de x1,9 a x2,0 la demanda cae 6 veces más que de x1,8 a x1,9.
  Explicación de Chen: el número redondo parece que "alguien lo inventó"; el 2,1 parece de un algoritmo.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Keith Chen (Uber) en NPR, Hidden Brain, 2016"

def car(d, cx, cy, s, col=C, body=K2):
    """Autito simple de frente/costado."""
    rrect(d, cx - s * 0.5, cy - s * 0.08, cx + s * 0.5, cy + s * 0.2, s * 0.08, fill=col)
    d.polygon([(S(cx - s * 0.3), S(cy - s * 0.08)), (S(cx - s * 0.18), S(cy - s * 0.3)),
               (S(cx + s * 0.2), S(cy - s * 0.3)), (S(cx + s * 0.33), S(cy - s * 0.08))], fill=col)
    d.polygon([(S(cx - s * 0.22), S(cy - s * 0.1)), (S(cx - s * 0.14), S(cy - s * 0.25)),
               (S(cx + s * 0.16), S(cy - s * 0.25)), (S(cx + s * 0.25), S(cy - s * 0.1))], fill=body)
    for x in (-0.3, 0.3):
        circle(d, cx + s * x, cy + s * 0.2, s * 0.11, fill=body)
        circle(d, cx + s * x, cy + s * 0.2, s * 0.05, fill=col)

def b1(d, t):
    blink = 1.0 if int(t * 3) % 2 == 0 else 0.35
    e = back(prog(t, 0, 0.4))
    if e > 0.02:
        battery(d, 520, 480, 420 * e, 200 * e, 0.06, mix(K, R, blink))
        if e > 0.9:
            text_c(d, 520, 640, "5%", "A", 110, mix(K, R, blink))
    pop_line(d, t, 0.15, 540, 900, "¿POCA BATERÍA", 150, C)
    pop_line(d, t, 0.4, 540, 1070, "TE HACE", 150, C)
    pop_line(d, t, 0.65, 540, 1240, "PAGAR MÁS?", 170, Y)
    slide_line(d, t, 1.4, 540, 1400, "lo contó un economista de Uber", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 260, "TARIFA DINÁMICA", 130, C)
    slide_line(d, lt, 0.25, 540, 380, "cuando hay mucha demanda, el viaje sale más caro", 40, C, kind="SemiBold", dy=25)
    e = ease_out(prog(lt, 0.3, 0.6))
    if e > 0:
        car(d, lerp(-200, 540, e), 620, 460)
    m = 1.0 + ease_out(prog(lt, 1.0, 1.4)) * 1.0
    p = back(prog(lt, 0.9, 0.35))
    if p > 0.02:
        col = mix(Y, R, clamp((m - 1.5) * 2))
        rrect(d, 540 - 300 * p, 1020 - 140 * p, 540 + 300 * p, 1020 + 140 * p, 50, fill=col)
        if p > 0.8:
            text_c(d, 540, 1020, f"x{m:.1f}".replace(".", ","), "A", 200, K, bg=col)
    slide_line(d, lt, 2.6, 540, 1270, "el precio se multiplica", 50, Y, kind="Bold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 260, "TU BATERÍA", 150, C)
    slide_line(d, lt, 0.25, 540, 410, "TE DELATA", 150, Y)
    lvl = lerp(1.0, 0.05, ease_in_out(prog(lt, 0.4, 1.4)))
    col = GREEN if lvl > 0.5 else (Y if lvl > 0.15 else R)
    battery(d, 520, 690, 460, 210, lvl, col)
    text_c(d, 520, 860, f"{int(round(lvl * 100))}%", "A", 90, col)
    slide_line(d, lt, 2.0, 540, 1010, "de lo que más predice si aceptás pagar más", 42, C, kind="SemiBold", dy=20)
    stamp(d, lt, 2.4, 540, 1190, 400, 105, "MENOS DE 5%", fill=R, ink=C, size=120)
    slide_line(d, lt, 2.8, 540, 1380, "“mejor me voy a casa”", 48, Y, kind="Bold", dy=15)
    slide_line(d, lt, 2.9, 540, 1480, SRC, 30, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 280, "¿Y LO USAN?", 150, C)
    p = back(prog(lt, 0.4, 0.4))
    if p > 0.02:
        rrect(d, 540 - 470 * p, 440, 540 + 470 * p, 900, 46, fill=K2, outline=Y, width=8)
        if p > 0.8:
            text_c(d, 140, 545, "“", "A", 160, Y, bg=K2)
            pop_line(d, lt, 0.7, 540, 600, "NO LO USAMOS", 110, C, bg=K2)
            pop_line(d, lt, 0.9, 540, 720, "PARA SUBIRTE", 100, C, bg=K2)
            pop_line(d, lt, 1.1, 540, 830, "EL PRECIO”", 100, Y, bg=K2)
    slide_line(d, lt, 1.6, 540, 990, "dijo Keith Chen, de Uber", 40, G, kind="SemiBold", dy=15)
    slide_line(d, lt, 2.2, 540, 1120, "pero el patrón lo vieron en sus datos", 46, C, kind="Bold", dy=20)
    e = back(prog(lt, 2.5, 0.35))
    if e > 0.02:
        phone(d, 540, 1420, 200 * e, 360 * e, buzz=0)
        if e > 0.9:
            battery(d, 540, 1420, 120, 60, 0.08, R)
    slide_line(d, lt, 2.8, 540, 1680, SRC, 30, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 260, "OTRO DATO RARO", 130, C)
    slide_line(d, lt, 0.25, 540, 380, "más gente acepta el viaje con...", 44, C, kind="SemiBold", dy=20)
    for cx, txt, t0, col, ink in [(300, "x2,0", 0.6, K2, G), (780, "x2,1", 1.0, Y, K)]:
        p = back(prog(lt, t0, 0.35))
        if p > 0.02:
            rrect(d, cx - 200 * p, 640 - 150 * p, cx + 200 * p, 640 + 150 * p, 50, fill=col)
            if p > 0.8: text_c(d, cx, 640, txt, "A", 150, ink, bg=col)
    if lt > 1.5:
        text_c(d, 780, 840, "GANA", "Black", 56, Y)
    if lt > 1.2:
        ban(d, 300, 640, 190, ease_out(prog(lt, 1.3, 0.3)), width=22)
    slide_line(d, lt, 1.8, 540, 1000, "el redondo parece que", 50, C, kind="Bold", dy=20)
    pill(d, lt, 2.1, 540, 1120, 800, "“ALGUIEN LO INVENTÓ”", fill=R, ink=C, size=52, h=110)
    slide_line(d, lt, 2.5, 540, 1260, "el 2,1 parece cosa de un algoritmo", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1360, SRC, 30, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 290, "CARGÁ EL CELU", 140, C)
    slide_line(d, lt, 0.25, 540, 440, "ANTES DE SALIR", 140, Y)
    lvl = lerp(0.05, 1.0, ease_out(prog(lt, 0.5, 1.6)))
    col = R if lvl < 0.15 else (Y if lvl < 0.5 else GREEN)
    battery(d, 520, 700, 400, 180, lvl, col)
    slide_line(d, lt, 1.0, 540, 890, "y con apuro, compará antes de aceptar", 44, C, kind="SemiBold", dy=20)
    pill(d, lt, 1.7, 540, 1050, 820, "¿CON CUÁNTA BATERÍA SALÍS?", fill=Y, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "buzz"); ev(0.15, "pop", -0.3); ev(0.4, "pop", 0.3); ev(0.65, "thump"); ev(1.4, "tap")
for k in range(4): ev(0.33 * (2 * k + 1) + 0.0, "tick", 0.2)
ev(4.05, "tap"); ev(4.25, "tap"); ev(4.3, "swipe"); ev(4.9, "pop")
for k in range(12): ev(5.0 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(6.6, "tap")
ev(8.05, "tap"); ev(8.25, "pop")
for k in range(12): ev(8.4 + k * 0.12, "tick", -0.2)
ev(10.0, "tap"); ev(10.2, "whoosh"); ev(10.4, "stamp"); ev(10.8, "tap"); ev(10.9, "click")
ev(12.05, "tap"); ev(12.4, "pop"); ev(12.7, "pop", -0.3); ev(12.9, "pop"); ev(13.1, "thump"); ev(13.6, "tap"); ev(14.2, "tap"); ev(14.5, "pop"); ev(14.6, "buzz"); ev(14.8, "click")
ev(16.05, "tap"); ev(16.25, "tap"); ev(16.6, "pop", -0.4); ev(17.0, "pop", 0.4); ev(17.3, "thump"); ev(17.5, "ding"); ev(17.8, "tap"); ev(18.1, "stamp"); ev(18.5, "tap"); ev(18.8, "click")
ev(20.05, "tap"); ev(20.25, "pop"); ev(20.5, "shimmer"); ev(21.0, "tap"); ev(21.7, "pop")

if __name__ == "__main__":
    main(BEATS_EP)
