"""Short 2026-12-05 15:00 — Curiosidades y hábitos: efecto Dunning-Kruger (el que menos sabe se cree crack).
Fuente: Kruger y Dunning, "Unskilled and unaware of it", Journal of Personality and Social Psychology 77(6), 1999
(Univ. de Cornell). Estudio 2: test de lógica, 45 universitarios; el cuarto de peor puntaje quedó en el percentil 12
y creyó estar en el 62 (puntaje) / 68 (habilidad). Los mejores se subestimaron. Estudio 4: tras un entrenamiento corto
en lógica, los de peor puntaje se calibraron (bajaron su estimación).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def crown(d, cx, cy, s, col=Y):
    pts = [(-0.5, 0.3), (-0.5, -0.25), (-0.25, 0.02), (0, -0.4), (0.25, 0.02), (0.5, -0.25), (0.5, 0.3)]
    d.polygon([(S(cx + x * s), S(cy + y * s)) for x, y in pts], fill=col)
    rrect(d, cx - s * 0.5, cy + s * 0.32, cx + s * 0.5, cy + s * 0.45, s * 0.04, fill=col)
    for x, y in ((-0.5, -0.25), (0, -0.4), (0.5, -0.25)):
        circle(d, cx + x * s, cy + y * s, s * 0.07, fill=col)

def check(d, cx, cy, s, col):
    d.line([S(cx - s * 0.4), S(cy), S(cx - s * 0.1), S(cy + s * 0.3), S(cx + s * 0.45), S(cy - s * 0.35)], fill=col, width=int(S(max(6, s * 0.16))), joint="curve")

def cross(d, cx, cy, s, col):
    w = int(S(max(6, s * 0.16)))
    d.line([S(cx - s * 0.35), S(cy - s * 0.35), S(cx + s * 0.35), S(cy + s * 0.35)], fill=col, width=w)
    d.line([S(cx + s * 0.35), S(cy - s * 0.35), S(cx - s * 0.35), S(cy + s * 0.35)], fill=col, width=w)

def magnifier(d, cx, cy, r, col=C):
    circle(d, cx, cy, r, outline=col, width=16)
    a = math.radians(45)
    d.line([S(cx + math.cos(a) * r), S(cy + math.sin(a) * r), S(cx + math.cos(a) * r * 2.0), S(cy + math.sin(a) * r * 2.0)], fill=col, width=S(30))

def scale_bar(d, lt, y, real, believed, t_real, t_bel):
    """Regla 0-100 con marcador real (rojo) y creído (amarillo)."""
    x0, x1 = 110, 970
    rrect(d, x0, y - 22, x1, y + 22, 22, fill=K2)
    for k in range(0, 101, 25):
        x = lerp(x0, x1, k / 100)
        text_c(d, x, y + 70, str(k), "Bold", 34, G)
    for v, t0, col, lab, up in ((real, t_real, R, "REAL", False), (believed, t_bel, Y, "CREÍAN", True)):
        q = ease_out(prog(lt, t0, 0.8))
        if q <= 0: continue
        val = v * q
        x = lerp(x0, x1, val / 100)
        if up:
            d.polygon([(S(x - 30), S(y - 80)), (S(x + 30), S(y - 80)), (S(x), S(y - 28))], fill=col)
            text_c(d, x, y - 180, f"{int(round(val))}", "A", 110, col)
            text_c(d, x, y - 110, lab, "Black", 34, col)
        else:
            d.polygon([(S(x - 30), S(y + 130)), (S(x + 30), S(y + 130)), (S(x), S(y + 78))], fill=col)
            text_c(d, x, y + 220, f"{int(round(val))}", "A", 110, col)
            text_c(d, x, y + 300, lab, "Black", 34, col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 300, "¿TE CREÉS UN CRACK?", 120, Y, dur=0.2)
    e = back(prog(t, 0.15, 0.4))
    if e > 0.02:
        bob = math.sin(t * 4) * 10
        crown(d, 540, 700 + bob, 380 * e)
    pop_line(d, t, 1.3, 540, 1080, "OJO: EL QUE MENOS SABE", 92, C)
    pop_line(d, t, 1.6, 540, 1210, "SUELE SER EL MÁS SEGURO", 92, Y)
    slide_line(d, t, 2.3, 540, 1350, "y tiene nombre: efecto Dunning-Kruger", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 250, "UN TEST DE LÓGICA", 120, C)
    slide_line(d, lt, 0.3, 540, 360, "45 universitarios de Cornell", 46, C, kind="SemiBold", dy=25)
    # hoja de examen que se va corrigiendo
    p = back(prog(lt, 0.3, 0.4))
    if p > 0.02:
        w, h = 560 * p, 640 * p
        rrect(d, 540 - w / 2, 800 - h / 2, 540 + w / 2, 800 + h / 2, 30, fill=C)
        if p > 0.9:
            marks = [True, False, False, True, False]
            for k, ok in enumerate(marks):
                y = 560 + k * 115
                d.line([S(320), S(y), S(620), S(y)], fill=(170, 170, 170), width=S(14))
                q = prog(lt, 0.9 + k * 0.22, 0.15)
                if q > 0:
                    (check if ok else cross)(d, 710, y, 80 * back(q), GREEN if ok else R)
    pop_line(d, lt, 2.1, 540, 1250, "DESPUÉS LES PREGUNTARON:", 80, C)
    pop_line(d, lt, 2.4, 540, 1360, "¿QUÉ TAN BIEN TE FUE?", 100, Y)
    slide_line(d, lt, 2.7, 540, 1470, "Kruger y Dunning, Journal of Personality and Social Psychology, 1999", 26, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 4 - 4
    slide_line(d, lt, 0.1, 540, 250, "LOS QUE PEOR LES FUE", 110, C)
    slide_line(d, lt, 0.3, 540, 350, "ranking de 0 a 100 entre todos", 44, C, kind="SemiBold", dy=25)
    scale_bar(d, lt, 800, 12, 62, 0.5, 1.2)
    sx, sy = shake(lt, 2.4, 0.3, 14)
    stamp(d, lt, 2.2, 540 + sx, 1300 + sy, 470, 95, "SE CREYERON 50 PUESTOS ARRIBA", fill=R, ink=C, size=66)
    slide_line(d, lt, 2.6, 540, 1460, "creían estar arriba del promedio", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.75, 540, 1530, "Kruger y Dunning, 1999", 30, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 250, "¿POR QUÉ PASA?", 130, C)
    # lupa que recorre errores: los ve borrosos
    e = back(prog(lt, 0.3, 0.35))
    if e > 0.02:
        for k in range(3):
            y = 560 + k * 140
            rrect(d, 200, y - 40, 880, y + 40, 20, fill=K2)
            text_l(d, 240, y, f"error {k + 1}", "Bold", 40, (70, 70, 70))
        mx = 540 + math.sin(lt * 2.2) * 220
        magnifier(d, mx, 700, 130 * e)
        text_c(d, mx, 700, "?", "A", 140, Y, scale=e)
    pop_line(d, lt, 1.4, 540, 1100, "PARA VER TUS ERRORES", 100, C)
    pop_line(d, lt, 1.7, 540, 1225, "NECESITÁS LO QUE TE FALTA", 86, Y)
    slide_line(d, lt, 2.4, 540, 1360, "si no sabés, tampoco sabés que no sabés", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1430, "Kruger y Dunning, 1999", 30, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "Y LOS MEJORES...", 125, C)
    pop_line(d, lt, 0.5, 540, 390, "SE SUBESTIMARON", 120, Y)
    # flecha que baja (los mejores) y escalón (aprender)
    q = ease_out(prog(lt, 0.7, 0.6))
    if q > 0:
        y0, y1 = 520, 520 + 300 * q
        d.line([S(300), S(y0), S(300), S(y1)], fill=Y, width=S(30))
        d.polygon([(S(250), S(y1 - 10)), (S(350), S(y1 - 10)), (S(300), S(y1 + 60))], fill=Y)
        text_c(d, 300, 940, "LOS QUE SABEN", "Black", 34, Y, alpha=q)
        text_c(d, 300, 985, "DUDAN MÁS", "Black", 34, Y, alpha=q)
    q2 = ease_out(prog(lt, 1.2, 0.6))
    if q2 > 0:
        for k in range(3):
            h = (k + 1) * 90
            x = 620 + k * 110
            rrect(d, x, 860 - h * q2, x + 100, 860, 10, fill=C)
        text_c(d, 780, 940, "APRENDER", "Black", 34, C, alpha=q2)
        text_c(d, 780, 985, "TE BAJA EL HUMO", "Black", 34, C, alpha=q2)
    slide_line(d, lt, 2.0, 540, 1160, "con una clase corta de lógica,", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.15, 540, 1225, "los que peor les fue se calcularon mejor", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1300, "Kruger y Dunning, 1999 (estudio 4)", 30, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "SI ESTÁS 100% SEGURO,", 94, C)
    slide_line(d, lt, 0.3, 540, 420, "PREGUNTÁ IGUAL", 125, Y)
    e = back(prog(lt, 0.5, 0.3))
    if e > 0.02:
        magnifier(d, 520, 640, 80 * e, col=Y)
    pop_line(d, lt, 1.5, 540, 930, "¿CONOCÉS A", 130, C)
    pop_line(d, lt, 1.7, 540, 1070, "ALGUIEN ASÍ?", 130, Y)
    pill(d, lt, 2.2, 540, 1240, 560, "COMENTÁ: SÍ O NO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop"); ev(0.5, "shimmer"); ev(1.3, "pop", -0.2); ev(1.6, "pop", 0.2); ev(2.3, "tap")
ev(4.1, "tap"); ev(4.3, "tap", 0.3); ev(4.35, "rustle")
for k, ok in enumerate([True, False, False, True, False]):
    ev(4.9 + k * 0.22, "tick" if ok else "click", 0.3)
ev(6.1, "pop", -0.2); ev(6.4, "pop", 0.2); ev(6.7, "tap")
ev(8.1, "tap"); ev(8.3, "tap", 0.3)
for k in range(6): ev(8.5 + k * 0.12, "tick", -0.3)
for k in range(6): ev(9.2 + k * 0.12, "tick", 0.3)
ev(10.0, "whoosh"); ev(10.2, "stamp"); ev(10.4, "thump"); ev(10.6, "tap"); ev(10.75, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(12.6, "swipe"); ev(13.4, "pop", -0.2); ev(13.7, "pop", 0.2); ev(14.4, "tap"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.5, "pop"); ev(16.7, "whoosh", -0.4); ev(17.2, "tick", 0.3); ev(17.35, "tick", 0.4); ev(17.5, "tick", 0.5)
ev(18.0, "tap"); ev(18.15, "tap"); ev(18.4, "tap")
ev(20.1, "tap"); ev(20.3, "thump"); ev(20.5, "pop"); ev(21.5, "pop", -0.2); ev(21.7, "pop", 0.2); ev(22.2, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
