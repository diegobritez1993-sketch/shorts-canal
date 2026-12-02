"""Short 2026-12-02 20:00 — Chicos y pantallas: auriculares y audición.
Fuentes: Dillard et al., "Prevalence and global estimates of unsafe listening practices in adolescents and young adults",
BMJ Global Health nov. 2022 (33 estudios, 19.046 personas de 12-34 años; 24% inseguro con dispositivos personales, 48% en lugares
con música fuerte; 0,67-1,35 mil millones en riesgo; usuarios suben hasta 105 dB; seguro 80 dB adultos / 75 dB chicos)
vía EurekAlert/BMJ 15/11/2022; OMS Q&A "Safe listening" (80 dB hasta 40 h por semana; no más del 60% del volumen máximo;
daño puede ser permanente; zumbido persistente -> consultar).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def headphones(d, cx, cy, s, col, t=0.0, waves=0.0):
    w = max(4, int(s * 0.09))
    d.arc([S(cx - s * 0.46), S(cy - s * 0.55), S(cx + s * 0.46), S(cy + s * 0.38)], 180, 360, fill=col, width=S(w))
    d.line([S(cx - s * 0.46 + w / 2), S(cy - s * 0.08), S(cx - s * 0.46 + w / 2), S(cy + s * 0.05)], fill=col, width=S(w))
    d.line([S(cx + s * 0.46 - w / 2), S(cy - s * 0.08), S(cx + s * 0.46 - w / 2), S(cy + s * 0.05)], fill=col, width=S(w))
    for side in (-1, 1):
        x = cx + side * s * 0.42
        rrect(d, x - s * 0.12, cy - s * 0.02, x + s * 0.12, cy + s * 0.34, s * 0.08, fill=col)
        if waves > 0:
            for k in range(3):
                ph = (t * 1.6 + k / 3) % 1.0
                r = s * (0.2 + ph * 0.35)
                a0, a1 = (-40, 40) if side == 1 else (140, 220)
                d.arc([S(x - r), S(cy + s * 0.16 - r), S(x + r), S(cy + s * 0.16 + r)], a0, a1,
                      fill=mix(K, R, waves * (1 - ph)), width=S(10))

def ear(d, cx, cy, s, col):
    d.arc([S(cx - s * 0.35), S(cy - s * 0.5), S(cx + s * 0.35), S(cy + s * 0.5)], 200, 120 + 360, fill=col, width=S(int(s * 0.08)))
    d.arc([S(cx - s * 0.15), S(cy - s * 0.25), S(cx + s * 0.18), S(cy + s * 0.12)], 180, 60 + 360, fill=col, width=S(int(s * 0.06)))

def b1(d, t):
    pop_line(d, t, 0.0, 540, 330, "¿TU HIJO VIVE", 140, C, dur=0.2)
    pop_line(d, t, 0.1, 540, 490, "CON AURICULARES?", 140, Y, dur=0.2)
    e = back(prog(t, 0.4, 0.4))
    if e > 0.02:
        headphones(d, 540, 900, 520 * e, C, t, waves=clamp((t - 0.9) * 2))
    pop_line(d, t, 1.8, 540, 1360, "OJO CON SUS OÍDOS", 115, R)
    slide_line(d, t, 2.3, 540, 1480, "lo que dicen 33 estudios con 19.046 jóvenes", 44, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 270, "MÁS DE", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "1.000 MILLONES", 165, Y)
    slide_line(d, lt, 0.6, 540, 540, "de jóvenes de 12 a 34 años", 46, C, kind="SemiBold", dy=25)
    wave = (lt - 1.2) * 900
    for r in range(4):
        for c in range(8):
            k = r * 8 + c
            p = back(prog(lt, 0.5 + k * 0.015, 0.3))
            if p <= 0.02: continue
            x, y = 155 + c * 110, 690 + r * 130
            col = C
            if wave > x - 100 and (k * 7) % 3 == 0:
                col = R
            person(d, x, y, 100 * p, col)
    pop_line(d, lt, 1.9, 540, 1300, "PODRÍAN PERDER", 110, C)
    pop_line(d, lt, 2.1, 540, 1430, "AUDICIÓN", 140, R)
    slide_line(d, lt, 2.5, 540, 1540, "estimación: entre 670 y 1.350 millones", 38, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1600, "revisión de 33 estudios · BMJ Global Health, 2022", 30, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    pop_line(d, lt, 0.1, 540, 290, "1 DE CADA 4", 160, Y)
    slide_line(d, lt, 0.4, 540, 410, "escucha a un volumen peligroso", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.5, 540, 470, "con auriculares o el celu", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        fr = 0.24 * ease_in_out(prog(lt, 0.8, 1.0))
        donut(d, 540, 800, 230 * e, fr, f"{int(round(fr * 100))}%", col=Y)
    slide_line(d, lt, 2.0, 540, 1150, "Y CASI LA MITAD (48%)", 100, C)
    slide_line(d, lt, 2.2, 540, 1270, "EN BOLICHES Y RECITALES", 90, R)
    slide_line(d, lt, 2.6, 540, 1380, "BMJ Global Health, 2022", 32, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "¿CUÁNTO ES MUCHO?", 120, C)
    x0, x1, y = 120, 960, 620
    rrect(d, x0, y - 45, x1, y + 45, 45, fill=(48, 48, 48))
    lvl = ease_in_out(prog(lt, 0.5, 1.6)) * 105 / 110
    seg = 22
    for i in range(seg):
        f0 = i / seg
        if f0 >= lvl: break
        db = f0 * 110
        col = GREEN if db < 80 else (Y if db < 92 else R)
        xa = x0 + 20 + (x1 - x0 - 40) * f0
        rrect(d, xa, y - 28, xa + (x1 - x0 - 40) / seg - 8, y + 28, 8, fill=col)
    mx = x0 + 20 + (x1 - x0 - 40) * 80 / 110
    if lt > 0.4:
        d.line([S(mx), S(y - 80), S(mx), S(y + 80)], fill=C, width=S(8))
        text_c(d, mx, y + 125, "80 dB", "A", 70, GREEN)
    slide_line(d, lt, 0.6, 540, 820, "seguro: hasta 40 h por semana (adultos)", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.8, 540, 880, "en chicos el límite es más bajo: 75 dB", 42, Y, kind="SemiBold", dy=25)
    sx, sy = shake(lt, 2.2, 0.35, 16)
    pop_line(d, lt, 1.6, 540, 1060, "MUCHOS LO SUBEN HASTA", 85, C)
    pop_line(d, lt, 2.0, 540 + sx, 1240 + sy, "105 dB", 220, R, dur=0.25)
    slide_line(d, lt, 2.6, 540, 1410, "OMS · BMJ Global Health, 2022", 32, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "EL PROBLEMA:", 110, C)
    pop_line(d, lt, 0.3, 540, 430, "NO DUELE", 170, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        ear(d, 330, 790, 300 * e, C)
        # "pelitos" del oído que se van cayendo
        for k in range(7):
            fall = ease_in_out(prog(lt, 1.0 + k * 0.18, 0.4))
            x = 540 + k * 55
            ang = math.radians(-90 + 70 * fall)
            L = 170 * e
            col = mix(Y, (90, 90, 90), fall)
            d.line([S(x), S(960), S(x + math.cos(ang) * L), S(960 + math.sin(ang) * L)], fill=col, width=S(14))
            circle(d, x + math.cos(ang) * L, 960 + math.sin(ang) * L, 12, fill=col)
        d.line([S(510), S(965), S(930), S(965)], fill=C, width=S(10))
    slide_line(d, lt, 1.6, 540, 1110, "el daño avanza de a poco", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.75, 540, 1175, "y puede ser permanente", 50, C, kind="SemiBold", dy=25)
    pill(d, lt, 2.3, 540, 1320, 900, "¿ZUMBIDO QUE NO SE VA? CONSULTÁ", fill=R, ink=C, size=40, h=100)
    slide_line(d, lt, 2.6, 540, 1430, "OMS, \"escucha segura\"", 32, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 290, "EL TRUCO:", 130, C)
    pop_line(d, lt, 0.3, 540, 450, "MÁXIMO 60%", 170, Y)
    slide_line(d, lt, 0.5, 540, 570, "del volumen, y pausas sin auriculares", 44, C, kind="SemiBold", dy=25)
    if lt > 0.5:
        v = 1.0 - 0.4 * ease_in_out(prog(lt, 0.9, 0.8))
        x0, x1, y = 170, 910, 740
        rrect(d, x0, y - 18, x1, y + 18, 18, fill=(60, 60, 60))
        col = GREEN if v <= 0.62 else R
        rrect(d, x0, y - 18, x0 + (x1 - x0) * v, y + 18, 18, fill=col)
        circle(d, x0 + (x1 - x0) * v, y, 42, fill=C)
        text_c(d, 540, y + 100, f"{int(round(v * 100))}%", "A", 80, col)
    pop_line(d, lt, 1.8, 540, 1080, "¿A CUÁNTO LO TIENE", 105, C)
    pop_line(d, lt, 2.0, 540, 1210, "EL TUYO?", 140, Y)
    slide_line(d, lt, 2.4, 540, 1330, "recomendación de la OMS", 34, G, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump"); ev(0.1, "pop", 0.2); ev(0.4, "shimmer")
for k in range(5): ev(0.9 + k * 0.2, "buzz" if k % 2 == 0 else "tick", -0.5 if k % 2 else 0.5)
ev(1.8, "stamp"); ev(2.3, "tap")
ev(4.1, "tap"); ev(4.3, "thump"); ev(4.6, "tap")
for k in range(10): ev(4.5 + k * 0.05, "tick", -0.5 + k * 0.1)
ev(5.9, "pop"); ev(6.1, "thump"); ev(6.5, "tap")
ev(8.1, "stamp"); ev(8.4, "tap"); ev(8.5, "tap", 0.3)
for k in range(8): ev(8.8 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(10.0, "pop", -0.2); ev(10.2, "pop", 0.2); ev(10.6, "tap")
ev(12.1, "tap")
for k in range(16): ev(12.5 + k * 0.1, "tick", -0.6 + k * 0.08)
ev(13.6, "pop"); ev(14.0, "stamp"); ev(14.1, "buzz"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.3, "thump"); ev(16.5, "pop")
for k in range(7): ev(17.0 + k * 0.18, "click", -0.3 + k * 0.1)
ev(17.6, "tap"); ev(18.3, "pop"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "thump"); ev(20.5, "tap")
for k in range(6): ev(20.9 + k * 0.13, "click", 0.2)
ev(21.7, "ding"); ev(21.8, "pop", -0.2); ev(22.0, "pop", 0.2); ev(22.4, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
