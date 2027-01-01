"""Short 2027-01-01 20:00 — Chicos y pantallas.
¿Tu hija se saca fotos con filtro? Encuesta a 556 chicas de 10 a 17 años en EE.UU. (Edelman Intelligence para Dove,
campaña "Reverse Selfie", abril 2021): 80% ya había usado un filtro o app de retoque para cambiar cómo se ve en fotos
a los 13 años; 77% intentó cambiar o esconder al menos una parte del cuerpo o rasgo antes de publicar una foto;
80% se compara con otras en redes; autoestima corporal baja: 48% de las que retocan sus fotos vs 28% de las que no
(encuesta: no prueba causa). Consejo: hablar de filtros, mostrar un antes y después, elogiar lo que hace y no cómo se ve.
Fuente: Unilever/Dove, "Behind the selfie: reversing the damage of digital distortion", 21/04/2021.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SKIN = (236, 196, 160)
PINK = (255, 120, 170)

def sparkle(d, cx, cy, s, col=Y):
    pts = []
    for k in range(8):
        a = k * math.pi / 4
        r = s if k % 2 == 0 else s * 0.28
        pts.append((S(cx + math.cos(a) * r), S(cy + math.sin(a) * r)))
    d.polygon(pts, fill=col)

def selfie_face(d, cx, cy, r, smooth, big_eyes=0.0):
    """Cara simple; smooth 0..1 = sin filtro → con filtro (piel lisa, ojos grandes, mejillas rosas)."""
    circle(d, cx, cy, r, fill=mix(SKIN, (250, 220, 195), smooth))
    # pelo
    d.chord([S(cx - r * 1.05), S(cy - r * 1.1), S(cx + r * 1.05), S(cy + r * 0.2)], 180, 360, fill=(60, 40, 30))
    er = r * (0.09 + 0.06 * big_eyes)
    for s in (-1, 1):
        circle(d, cx + s * r * 0.36, cy + r * 0.05, er, fill=K)
        circle(d, cx + s * r * 0.36 + er * 0.35, cy + r * 0.05 - er * 0.35, er * 0.3, fill=C)
        if smooth > 0.3:
            circle(d, cx + s * r * 0.55, cy + r * 0.35, r * 0.13, fill=mix(SKIN, PINK, (smooth - 0.3) * 0.9))
    # granitos / ojeras que se borran
    if smooth < 1:
        spot = mix((200, 120, 100), SKIN, smooth)
        for (ox, oy) in ((0.2, 0.42), (-0.5, -0.1), (0.55, -0.05), (-0.15, 0.55)):
            circle(d, cx + ox * r, cy + oy * r, r * 0.04, fill=spot)
    d.arc([S(cx - r * 0.25), S(cy + r * 0.35), S(cx + r * 0.25), S(cy + r * 0.62)], 20, 160, fill=K, width=S(8))

def slider(d, x0, y, label, v, w=860):
    text_l(d, x0, y - 45, label, "Bold", 42, C)
    rrect(d, x0, y, x0 + w, y + 16, 8, fill=(70, 70, 70))
    rrect(d, x0, y, x0 + w * v, y + 16, 8, fill=PINK)
    circle(d, x0 + w * v, y + 8, 28, fill=C)

def b1(d, t):
    # celular con una cara; una barra de escaneo pasa el "filtro"
    e = back(prog(t, 0.0, 0.35))
    if e > 0.02:
        phone(d, 540, 560, 420 * e, 700 * e)
        if e > 0.9:
            sm = ease_in_out(prog(t, 0.9, 1.6))
            selfie_face(d, 540, 590, 140, sm, big_eyes=sm)
            sy = lerp(260, 880, prog(t, 0.9, 1.6))
            if 0.9 < t < 2.5:
                d.line([S(350), S(sy), S(730), S(sy)], fill=PINK, width=S(6))
            for k, (ox, oy) in enumerate(((-150, -180), (160, -120), (140, 170), (-160, 130))):
                p = prog(t, 2.0 + k * 0.15, 0.3)
                if p > 0: sparkle(d, 540 + ox, 590 + oy, 34 * back(p))
    pop_line(d, t, 0.1, 540, 1110, "¿TU HIJA SE SACA", 130, C)
    pop_line(d, t, 0.4, 540, 1260, "FOTOS CON FILTRO?", 135, Y)
    slide_line(d, t, 1.4, 540, 1400, "la cara que sube no es la del espejo", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "A LOS 13 AÑOS", 130, C)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        fr = 0.80 * ease_in_out(prog(lt, 0.6, 1.0))
        donut(d, 540, 700, 290 * e, fr, f"{int(round(fr * 100))}%", col=PINK)
    sx, sy = shake(lt, 1.9, 0.35, 14)
    pop_line(d, lt, 1.7, 540 + sx, 1110 + sy, "8 DE CADA 10", 150, Y, dur=0.28)
    slide_line(d, lt, 2.1, 540, 1240, "ya había usado un filtro o una app", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.2, 540, 1300, "para cambiar cómo se ve en las fotos", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.5, 540, 1390, "encuesta de Dove (Edelman) a 556 chicas de 10-17", 34, G, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.55, 540, 1440, "años, EE.UU., abril 2021", 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 250, "ANTES DE SUBIR", 120, C)
    slide_line(d, lt, 0.3, 540, 370, "UNA FOTO...", 120, Y)
    labels = ["piel más lisa", "cara más fina", "ojos más grandes"]
    for k, lab in enumerate(labels):
        p = ease_out(prog(lt, 0.5 + k * 0.2, 0.3))
        if p <= 0: continue
        v = 0.1 + 0.8 * ease_in_out(prog(lt, 0.9 + k * 0.3, 0.7))
        slider(d, 110 - 60 * (1 - p), 610 + k * 160, lab, v)
    stamp(d, lt, 2.0, 540, 1130, 200, 100, "77%", fill=PINK, ink=K, size=150)
    slide_line(d, lt, 2.3, 540, 1290, "intentó cambiar o esconder", 48, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.4, 540, 1355, "algo de su cara o su cuerpo", 48, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1440, "Dove / Edelman, 2021", 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "Y DESPUÉS", 120, C)
    slide_line(d, lt, 0.3, 540, 380, "SE COMPARA", 140, Y)
    # 10 chicas: 8 se iluminan y les aparece un celu al lado
    for i in range(10):
        r, c = divmod(i, 5)
        x, y = 180 + c * 180, 640 + r * 270
        e = back(prog(lt, 0.4 + i * 0.06, 0.3))
        if e < 0.05: continue
        on = i < 8 and lt > 1.3 + i * 0.08
        col = Y if on else (90, 90, 90)
        person(d, x, y, 170 * e, col)
        if on:
            rrect(d, x + 45, y - 20, x + 80, y + 45, 8, outline=C, width=4)
    pop_line(d, lt, 2.2, 540, 1270, "8 DE CADA 10", 130, C)
    slide_line(d, lt, 2.5, 540, 1390, "se compara con otras en las redes", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1460, "Dove / Edelman, 2021", 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "¿Y CÓMO SE SIENTE", 110, C)
    slide_line(d, lt, 0.3, 540, 385, "CON SU CUERPO?", 120, Y)
    slide_line(d, lt, 0.5, 540, 500, "autoestima corporal baja:", 46, C, kind="SemiBold", dy=20)
    rows = [("retoca sus fotos", 0.48, "48%", R), ("no las retoca", 0.28, "28%", (110, 110, 110))]
    for k, (lab, v, txt, col) in enumerate(rows):
        p = ease_out(prog(lt, 0.7 + k * 0.5, 0.6))
        if p <= 0: continue
        y = 640 + k * 240
        text_l(d, 110, y, lab, "Bold", 46, C)
        w = 1400 * v * p
        rrect(d, 110, y + 45, 110 + w, y + 145, 22, fill=col)
        text_l(d, 110 + w + 25, y + 95, txt, "A", 80, C)
    pop_line(d, lt, 2.1, 540, 1250, "OJO CON ESTO", 140, R)
    slide_line(d, lt, 2.4, 540, 1380, "es una encuesta: no prueba que el filtro", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.45, 540, 1435, "sea la causa, pero van juntos", 40, C, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 280, "EL CONSEJO:", 120, C)
    slide_line(d, lt, 0.3, 540, 410, "HABLÁ DE FILTROS", 130, Y)
    pill(d, lt, 0.6, 540, 560, 880, "MOSTRALE UN ANTES Y DESPUÉS", fill=K2, ink=C, size=40, h=100)
    pill(d, lt, 0.9, 540, 690, 880, "ELOGIÁ LO QUE HACE, NO CÓMO SE VE", fill=K2, ink=C, size=38, h=100)
    slide_line(d, lt, 1.3, 540, 810, "y si la ves mal, pedí ayuda", 44, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.8, 540, 1020, "¿TU HIJA USA", 130, C)
    pop_line(d, lt, 2.05, 540, 1165, "FILTROS?", 150, Y)
    pop_line(d, lt, 2.35, 540, 1310, "SÍ O NO", 110, C)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.05, "pop"); ev(0.15, "thump"); ev(0.45, "pop", 0.3); ev(0.9, "shimmer"); ev(1.4, "tap")
for k in range(4): ev(2.0 + k * 0.15, "ding" if k == 0 else "pop", -0.5 + k * 0.33)
ev(4.1, "tap"); ev(4.35, "pop")
for k in range(10): ev(4.6 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(5.75, "thump"); ev(5.9, "stamp"); ev(6.1, "tap"); ev(6.5, "tap")
ev(8.1, "tap"); ev(8.3, "tap")
for k in range(3): ev(8.5 + k * 0.2, "pop", -0.4 + k * 0.4); ev(8.95 + k * 0.3, "swipe", -0.4 + k * 0.4)
ev(9.85, "stamp"); ev(10.3, "tap"); ev(10.7, "tap")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(10): ev(12.4 + k * 0.06, "pop", -0.6 + (k % 5) * 0.3)
for k in range(8): ev(13.3 + k * 0.08, "tick", 0.3 if k % 2 else -0.3)
ev(14.2, "thump"); ev(14.5, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.5, "tap"); ev(16.7, "swipe", -0.3); ev(17.2, "swipe", 0.3); ev(18.1, "thump"); ev(18.4, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "swipe"); ev(20.9, "swipe"); ev(21.3, "tap"); ev(21.8, "pop"); ev(22.05, "pop"); ev(22.35, "thump")

if __name__ == "__main__":
    main(BEATS_EP)
