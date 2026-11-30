"""Short 2026-11-30 20:00 — Chicos y pantallas: los bebés no aprenden sonidos de un idioma con videos, sí con personas.
Fuente: Kuhl, Tsao y Liu, "Foreign-language experience in infancy: effects of short-term exposure and social interaction
on phonetic learning", PNAS julio 2003 (comunicado Univ. de Washington 14/07/2003).
- Bebés de 9 meses de EE.UU. escucharon chino mandarín: 12 sesiones de 25 min en 4 semanas (menos de 5 h).
- Con hablantes en vivo: aprendieron a distinguir sonidos del mandarín, al nivel de bebés de Taiwán con 10 meses de escucharlo.
- Con DVD o solo audio: no hubo aprendizaje fonético; igual que los bebés que solo escucharon inglés; prestaron menos atención.
- Kuhl: "...pero solo si el idioma lo produce un humano".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SKIN = (240, 196, 150)
BLUE = (70, 120, 230)

def baby(d, cx, cy, s, t=0.0, happy=True):
    """Carita de bebé dibujada con primitivas."""
    circle(d, cx - s * 0.47, cy + s * 0.02, s * 0.12, fill=SKIN)   # orejas
    circle(d, cx + s * 0.47, cy + s * 0.02, s * 0.12, fill=SKIN)
    circle(d, cx, cy, s * 0.48, fill=SKIN)
    # rulito
    d.arc([S(cx - s * 0.08), S(cy - s * 0.62), S(cx + s * 0.1), S(cy - s * 0.42)], 160, 420, fill=CHOC, width=int(S(max(4, s * 0.035))))
    blink = 0.15 if (t % 2.6) < 0.12 else 1.0
    for sx in (-1, 1):
        ex, ey = cx + sx * s * 0.17, cy - s * 0.02
        d.ellipse([S(ex - s * 0.05), S(ey - s * 0.065 * blink), S(ex + s * 0.05), S(ey + s * 0.065 * blink)], fill=K)
        circle(d, cx + sx * s * 0.3, cy + s * 0.14, s * 0.07, fill=(245, 160, 150))
    if happy:
        d.arc([S(cx - s * 0.13), S(cy + s * 0.08), S(cx + s * 0.13), S(cy + s * 0.3)], 20, 160, fill=K, width=int(S(max(4, s * 0.03))))
    else:
        circle(d, cx, cy + s * 0.22, s * 0.045, fill=K)

CHOC = (120, 80, 45)

def tv(d, cx, cy, w, h, t, on=True):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 30, fill=K2, outline=C, width=10)
    if on:
        rrect(d, cx - w / 2 + 30, cy - h / 2 + 30, cx + w / 2 - 30, cy + h / 2 - 30, 16, fill=(40, 60, 110))
        person(d, cx, cy + h * 0.12, h * 0.55, mix((40, 60, 110), C, 0.55))
        for k in range(5):
            yy = cy - h / 2 + 40 + ((k * 37 + t * 300) % (h - 80))
            d.line([S(cx - w / 2 + 30), S(yy), S(cx + w / 2 - 30), S(yy)], fill=(55, 78, 130), width=S(3))
    d.line([S(cx - 60), S(cy + h / 2), S(cx - 100), S(cy + h / 2 + 50)], fill=C, width=S(10))
    d.line([S(cx + 60), S(cy + h / 2), S(cx + 100), S(cy + h / 2 + 50)], fill=C, width=S(10))

def speaker(d, cx, cy, s, t):
    rrect(d, cx - s * 0.45, cy - s * 0.2, cx - s * 0.15, cy + s * 0.2, 8, fill=C)
    d.polygon([(S(cx - s * 0.18), S(cy - s * 0.2)), (S(cx + s * 0.15), S(cy - s * 0.45)), (S(cx + s * 0.15), S(cy + s * 0.45)), (S(cx - s * 0.18), S(cy + s * 0.2))], fill=C)
    for k in range(3):
        r = s * (0.3 + k * 0.17)
        a = 0.5 + 0.5 * math.sin(t * 6 - k)
        d.arc([S(cx + s * 0.1 - r), S(cy - r), S(cx + s * 0.1 + r), S(cy + r)], -40, 40, fill=mix(K, C, a), width=S(10))

def check(d, cx, cy, s, p, col=GREEN):
    pts = [(cx - s * 0.5, cy), (cx - s * 0.15, cy + s * 0.35), (cx + s * 0.55, cy - s * 0.4)]
    if p <= 0: return
    if p < 0.4:
        q = p / 0.4
        d.line([S(pts[0][0]), S(pts[0][1]), S(lerp(pts[0][0], pts[1][0], q)), S(lerp(pts[0][1], pts[1][1], q))], fill=col, width=int(S(s * 0.16)))
    else:
        q = (p - 0.4) / 0.6
        d.line([S(pts[0][0]), S(pts[0][1]), S(pts[1][0]), S(pts[1][1]), S(lerp(pts[1][0], pts[2][0], q)), S(lerp(pts[1][1], pts[2][1], q))], fill=col, width=int(S(s * 0.16)), joint="curve")

def cross(d, cx, cy, s, p, col=R):
    for k, (a, b) in enumerate([((-1, -1), (1, 1)), ((1, -1), (-1, 1))]):
        q = clamp(p * 2 - k)
        if q > 0:
            x0, y0 = cx + a[0] * s * 0.4, cy + a[1] * s * 0.4
            x1, y1 = cx + b[0] * s * 0.4, cy + b[1] * s * 0.4
            d.line([S(x0), S(y0), S(lerp(x0, x1, q)), S(lerp(y0, y1, q))], fill=col, width=int(S(s * 0.16)))

def b1(d, t):
    pop_line(d, t, 0.0, 540, 260, "¿TU BEBÉ APRENDE", 125, C, dur=0.25)
    pop_line(d, t, 0.2, 540, 420, "IDIOMAS", 175, Y, dur=0.25)
    pop_line(d, t, 0.4, 540, 580, "CON VIDEOS?", 150, Y, dur=0.25)
    e = back(prog(t, 0.6, 0.4))
    if e > 0.02:
        tv(d, 700, 1000, 420 * e, 300 * e, t)
        baby(d, 300, 1080, 300 * e, t, happy=True)
    stamp(d, t, 1.6, 540, 1500, 400, 95, "UN ESTUDIO DICE QUE NO", fill=R, ink=C, size=80)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "BEBÉS DE", 110, C)
    pop_line(d, lt, 0.3, 540, 410, "9 MESES", 180, Y)
    slide_line(d, lt, 0.55, 540, 530, "de EE.UU. escucharon chino mandarín", 44, C, kind="SemiBold", dy=25)
    # 12 sesiones que se van llenando
    for k in range(12):
        x = 210 + (k % 4) * 220; y = 720 + (k // 4) * 200
        p = ease_out(prog(lt, 0.8 + k * 0.1, 0.25))
        if p > 0:
            rrect(d, x - 85 * p, y - 75 * p, x + 85 * p, y + 75 * p, 24, fill=Y if p >= 1 else K2, outline=Y, width=5)
            if p >= 1: text_c(d, x, y, "25'", "A", 70, K, bg=Y)
    pop_line(d, lt, 2.2, 540, 1330, "12 SESIONES DE 25 MIN", 105, C)
    slide_line(d, lt, 2.5, 540, 1440, "en 4 semanas: menos de 5 horas en total", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1510, "Kuhl, Tsao y Liu, PNAS 2003 · Univ. de Washington", 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "CON UNA PERSONA", 115, C)
    pop_line(d, lt, 0.3, 540, 400, "EN VIVO", 160, GREEN)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        person(d, 330, 820, 420 * e, BLUE)
        baby(d, 760, 830, 260 * e, lt)
        if lt > 0.9:
            bubble(d, 520, 600 + 10 * math.sin(lt * 5), 150, C)
    check(d, 540, 1060, 150, ease_out(prog(lt, 1.4, 0.4)))
    pop_line(d, lt, 1.6, 540, 1250, "APRENDIERON", 150, GREEN)
    slide_line(d, lt, 2.0, 540, 1370, "a distinguir sonidos del mandarín", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1430, "al nivel de bebés de Taiwán", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.35, 540, 1490, "que lo escuchaban hacía 10 meses", 44, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "CON VIDEO", 125, C)
    slide_line(d, lt, 0.25, 540, 400, "O SOLO AUDIO", 125, C)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        tv(d, 330, 760, 360 * e, 260 * e, lt)
        speaker(d, 780, 760, 260 * e, lt)
    cross(d, 330, 760, 260, ease_out(prog(lt, 1.2, 0.35)))
    cross(d, 780, 760, 260, ease_out(prog(lt, 1.45, 0.35)))
    stamp(d, lt, 1.9, 540, 1150, 240, 110, "NADA", fill=R, ink=C, size=150)
    slide_line(d, lt, 2.4, 540, 1340, "no aprendieron los sonidos:", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.55, 540, 1400, "igual que los que solo oyeron inglés", 46, C, kind="SemiBold", dy=25)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "ADEMÁS PRESTARON", 115, C)
    pop_line(d, lt, 0.3, 540, 400, "MENOS ATENCIÓN", 140, Y)
    slide_line(d, lt, 0.5, 540, 500, "los de video o audio", 46, C, kind="SemiBold", dy=25)
    # comillas + cita
    e = back(prog(lt, 0.9, 0.35))
    if e > 0.02:
        text_c(d, 540, 720, "“", "A", 300, Y, scale=e)
    pop_line(d, lt, 1.2, 540, 900, "SOLO SI EL IDIOMA", 115, C)
    pop_line(d, lt, 1.5, 540, 1040, "LO HABLA UN HUMANO", 115, Y)
    slide_line(d, lt, 2.0, 540, 1160, "— Patricia Kuhl, la investigadora", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1220, "(comunicado Univ. de Washington, 2003)", 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 290, "EL CONSEJO:", 130, C)
    slide_line(d, lt, 0.3, 540, 440, "HABLALE Y CANTALE", 120, Y)
    slide_line(d, lt, 0.45, 540, 575, "MIRÁNDOLO", 140, Y)
    e = back(prog(lt, 0.7, 0.35))
    if e > 0.02:
        heart(d, 540, 750, 170 * e, R)
        baby(d, 540, 1010, 220 * e, lt)
    slide_line(d, lt, 1.2, 540, 1220, "la pantalla no reemplaza a una persona", 44, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.7, 540, 1380, 1000, "¿LE PONÉS VIDEOS PARA QUE APRENDA?", fill=Y, ink=K, size=36, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.4, "pop"); ev(0.6, "shimmer"); ev(1.6, "stamp")
ev(4.1, "tap", -0.3); ev(4.3, "thump"); ev(4.55, "tap", 0.3)
for k in range(12): ev(4.85 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(6.2, "pop"); ev(6.5, "tap"); ev(6.7, "tap", 0.2)
ev(8.1, "tap", -0.3); ev(8.3, "pop", 0.3); ev(8.45, "pop", -0.3); ev(8.9, "pop", 0.2)
ev(9.4, "ding"); ev(9.6, "thump"); ev(10.0, "tap"); ev(10.2, "tap", 0.2)
ev(12.1, "tap", -0.3); ev(12.25, "tap", 0.3); ev(12.45, "pop")
ev(13.2, "click", -0.4); ev(13.45, "click", 0.4); ev(13.9, "stamp"); ev(14.4, "tap"); ev(14.55, "tap")
ev(16.1, "tap", -0.3); ev(16.3, "pop", 0.3); ev(16.5, "tap"); ev(16.95, "pop")
ev(17.2, "pop", -0.2); ev(17.5, "thump"); ev(18.0, "tap"); ev(18.2, "tap", 0.2)
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.75, "shimmer"); ev(21.2, "tap"); ev(21.7, "pop")

if __name__ == "__main__":
    main(BEATS_EP)
