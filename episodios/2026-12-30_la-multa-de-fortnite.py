"""Short 2026-12-30 20:00 — Chicos y pantallas.
La multa récord de Fortnite: la FTC (EE.UU., 19/12/2022) acordó con Epic Games US$ 520 millones:
275 M de multa por juntar datos de menores de 13 sin permiso de los padres (COPPA) y 245 M de devolución
por "patrones oscuros" (botones confusos que hacían comprar con un toque; hasta 2018 los chicos compraban sin
permiso). Chat de voz y texto prendidos por defecto, con chicos emparejados con desconocidos; hubo chicos
acosados, amenazados e insultados. Epic dice que ya cambió esas prácticas.
Fuentes: FTC, comunicado 19/12/2022; NPR 19/12/2022.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def gamepad(d, cx, cy, s, col=(70, 70, 76), btn_glow=0.0):
    # cuerpo con dos "agarres"
    circle(d, cx - s * 0.62, cy + s * 0.12, s * 0.34, fill=col)
    circle(d, cx + s * 0.62, cy + s * 0.12, s * 0.34, fill=col)
    rrect(d, cx - s * 0.8, cy - s * 0.32, cx + s * 0.8, cy + s * 0.3, s * 0.3, fill=col)
    # cruceta
    rrect(d, cx - s * 0.62, cy - s * 0.06, cx - s * 0.3, cy + s * 0.06, 6, fill=C)
    rrect(d, cx - s * 0.52, cy - s * 0.16, cx - s * 0.4, cy + s * 0.16, 6, fill=C)
    # botones
    for i, (dx, dy) in enumerate([(0.46, -0.13), (0.6, 0.0), (0.46, 0.13), (0.32, 0.0)]):
        c = mix(C, Y, btn_glow) if i == 0 else C
        circle(d, cx + s * dx, cy + s * dy, s * 0.06 * (1 + 0.5 * btn_glow if i == 0 else 1), fill=c)

def coin(d, cx, cy, r):
    circle(d, cx, cy, r, fill=Y)
    circle(d, cx, cy, r * 0.7, outline=(200, 160, 0), width=max(2, int(r * 0.12)))
    text_c(d, cx, cy, "$", "Black", int(r * 1.0), K, bg=Y)

def kid(d, cx, cy, s, col):
    person(d, cx, cy, s, col)

def b1(d, t):
    e = back(prog(t, 0.0, 0.4))
    glow = 0.5 + 0.5 * math.sin(t * 8)
    if e > 0.02: gamepad(d, 540, 560, 380 * e, btn_glow=glow)
    # monedas que saltan del control
    for k in range(6):
        p = ((t * 0.9 + k / 6) % 1.0)
        if t < 0.5: break
        x = 540 + (k - 2.5) * 90 + math.sin(k * 2.1) * 30
        y = 420 - p * 260
        coin(d, x, y, 34 * (1 - p * 0.3))
    pop_line(d, t, 0.3, 540, 960, "¿TU HIJO JUEGA", 140, C)
    pop_line(d, t, 0.6, 540, 1120, "FORTNITE?", 170, Y)
    pop_line(d, t, 1.4, 540, 1300, "SU CREADOR PAGÓ", 100, C)
    pop_line(d, t, 1.7, 540, 1440, "US$ 520 MILLONES", 140, R)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "EL CHAT DE VOZ", 130, C)
    slide_line(d, lt, 0.3, 540, 400, "VENÍA PRENDIDO", 130, Y)
    for k, lab in enumerate(["Chat de voz", "Chat de texto"]):
        e = ease_out(prog(lt, 0.6 + k * 0.2, 0.3))
        if e <= 0: continue
        q = ease_in_out(prog(lt, 1.2 + k * 0.3, 0.35))
        toggle_row(d, 110, 560 + k * 190 + 40 * (1 - e), lab, q)
    pill(d, lt, 2.2, 540, 1040, 640, "DE FÁBRICA", fill=R, ink=C, size=48, h=100)
    slide_line(d, lt, 2.5, 540, 1170, "también para chicos y adolescentes", 44, C, kind="SemiBold", dy=25)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "Y LOS JUNTABA", 130, C)
    slide_line(d, lt, 0.3, 540, 400, "CON DESCONOCIDOS", 120, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02: kid(d, 540, 800, 200 * e, Y)
    for k in range(6):
        a = -math.pi / 2 + (k - 2.5) * 0.55
        p = back(prog(lt, 0.8 + k * 0.12, 0.35))
        if p < 0.02: continue
        x, y = 540 + math.cos(a) * 330 * 1.0, 870 + math.sin(a) * 330 * 0.3 + 120
        x = 540 + (k - 2.5) * 165
        y = 1060 if k % 2 else 1000
        kid(d, x, y, 170 * p, (90, 90, 96))
        text_c(d, x, y - 60, "?", "Black", int(70 * p), C, bg=(90, 90, 96))
    sx, sy = shake(lt, 2.1, 0.3, 12)
    pop_line(d, lt, 1.9, 540 + sx, 1300 + sy, "ACOSO Y AMENAZAS", 115, R)
    slide_line(d, lt, 2.4, 540, 1420, "hubo chicos insultados y amenazados", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1490, "FTC (EE.UU.), dic. 2022", 36, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "UN BOTÓN", 140, C)
    slide_line(d, lt, 0.3, 540, 400, "= UNA COMPRA", 140, Y)
    # botón gigante que se aprieta solo
    for k in range(3):
        p = prog(lt, 0.8 + k * 0.6, 0.25)
        if 0 < p < 1:
            circle(d, 540, 780, 190 + 120 * p, outline=mix(K, Y, 1 - p), width=8)
    press = 1 - abs(math.sin((lt - 0.8) * math.pi / 0.6)) if lt > 0.8 else 0
    circle(d, 540, 800, 180, fill=(60, 60, 60))
    circle(d, 540, 780 + 14 * press, 170, fill=Y)
    text_c(d, 540, 780 + 14 * press, "A", "Black", 140, K, bg=Y)
    # monedas que se van
    for k in range(3):
        p = prog(lt, 0.85 + k * 0.6, 0.7)
        if 0 < p < 1:
            coin(d, 540 + (k - 1) * 260 * p, 780 - 380 * ease_out(p), 46)
    pop_line(d, lt, 1.9, 540, 1130, "COMPRAS SIN QUERER", 115, R)
    slide_line(d, lt, 2.3, 540, 1250, "botones confusos: al despertar la consola", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1305, "o en la pantalla de carga", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1400, "y hasta 2018, sin permiso de los padres", 42, Y, kind="SemiBold", dy=25)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "LA MULTA RÉCORD", 130, C)
    n = 520 * ease_out(prog(lt, 0.3, 1.0))
    stamp(d, lt, 1.4, 540, 520, 430, 115, "US$ 520 MILLONES", size=110)
    if lt < 1.4:
        pop_line(d, lt, 0.3, 540, 520, f"US$ {int(n)} M", 160, Y)
    e1 = ease_out(prog(lt, 1.9, 0.35))
    if e1 > 0:
        rrect(d, 110, 720 + 30 * (1 - e1), 970, 900 + 30 * (1 - e1), 40, fill=K2)
        text_c(d, 540, 780 + 30 * (1 - e1), "275 M DE MULTA", "A", 80, Y, bg=K2)
        text_c(d, 540, 855 + 30 * (1 - e1), "datos de menores de 13 sin permiso", "SemiBold", 38, C, bg=K2)
    e2 = ease_out(prog(lt, 2.3, 0.35))
    if e2 > 0:
        rrect(d, 110, 940 + 30 * (1 - e2), 970, 1120 + 30 * (1 - e2), 40, fill=K2)
        text_c(d, 540, 1000 + 30 * (1 - e2), "245 M A DEVOLVER", "A", 80, Y, bg=K2)
        text_c(d, 540, 1075 + 30 * (1 - e2), "a quienes compraron sin querer", "SemiBold", 38, C, bg=K2)
    slide_line(d, lt, 2.8, 540, 1230, "Epic dice que ya cambió todo eso", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.9, 540, 1295, "FTC, comunicado 19/12/2022", 36, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "REVISÁ HOY", 150, Y)
    for k, lab in enumerate(["Chat con extraños", "Compras con clave"]):
        e = ease_out(prog(lt, 0.4 + k * 0.2, 0.3))
        if e <= 0: continue
        q = (1 - ease_in_out(prog(lt, 0.9, 0.35))) if k == 0 else ease_in_out(prog(lt, 1.2, 0.35))
        toggle_row(d, 110, 460 + k * 190 + 40 * (1 - e), lab, q)
    slide_line(d, lt, 1.5, 540, 900, "en el control parental del juego y la consola", 40, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.9, 540, 1100, "¿YA LO REVISASTE?", 120, C)
    pop_line(d, lt, 2.2, 540, 1240, "SÍ O NO", 120, Y)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop"); ev(0.3, "pop", -0.3); ev(0.6, "pop", 0.3)
for k in range(4): ev(0.6 + k * 0.28, "ding", -0.4 + k * 0.25)
ev(1.4, "tap"); ev(1.7, "stamp")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3); ev(4.6, "swipe"); ev(4.8, "swipe")
ev(5.2, "toggle", -0.2); ev(5.5, "toggle", 0.2); ev(6.2, "thump"); ev(6.5, "tap")
ev(8.1, "tap"); ev(8.3, "tap"); ev(8.4, "pop")
for k in range(6): ev(8.8 + k * 0.12, "pop", -0.5 + k * 0.2)
ev(9.9, "thump"); ev(10.1, "buzz"); ev(10.4, "tap"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(3): ev(12.8 + k * 0.6, "click"); ev(12.85 + k * 0.6, "ding", -0.4 + k * 0.4)
ev(13.9, "thump"); ev(14.3, "tap"); ev(14.4, "tap"); ev(14.7, "tap")
ev(16.1, "tap")
for k in range(10): ev(16.3 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(17.2, "whoosh"); ev(17.4, "stamp"); ev(17.9, "pop", -0.2); ev(18.3, "pop", 0.2); ev(18.8, "tap"); ev(18.9, "tap")
ev(20.1, "pop"); ev(20.4, "swipe"); ev(20.6, "swipe"); ev(20.9, "toggle", -0.2); ev(21.2, "toggle", 0.2); ev(21.5, "tap"); ev(21.9, "pop"); ev(22.2, "thump")

if __name__ == "__main__":
    main(BEATS_EP)
