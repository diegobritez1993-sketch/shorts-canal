"""Short 2026-12-07 20:00 — Mente y emociones: mirar noticias malas sin parar (cobertura de una tragedia y estrés agudo).
Fuente: Holman, Garfin y Silver, "Media's role in broadcasting acute stress following the Boston Marathon bombings",
PNAS 111(1), 2014 (Univ. de California, Irvine). Encuesta a 4.675 adultos de EE.UU. entre el 29/04 y el 13/05/2013
(2-4 semanas después del atentado). 6 h o más por día de cobertura → ~9 veces más probable estrés agudo alto que
con menos de 1,5 h (OR ajustado 9,56); se asoció con MÁS estrés agudo que haber estado en el lugar o cerca;
los síntomas subían con cada hora extra. Holman: mirar las imágenes una y otra vez "no es productivo y puede hacer daño".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Holman, Garfin y Silver, PNAS, 2014"

def news_feed(d, t, cx, cy, w, h, speed=120, alpha=1.0):
    """Pantalla de celu con titulares rojos que bajan sin parar."""
    phone(d, cx, cy, w, h)
    x0, x1 = cx - w / 2 + 40, cx + w / 2 - 40
    top, bot = cy - h / 2 + 90, cy + h / 2 - 50
    rowh = 150
    off = (t * speed) % rowh
    k = 0
    y = top - off
    while y < bot:
        if y + rowh - 20 > top:
            ya, yb = max(top, y), min(bot, y + rowh - 20)
            if yb - ya > 20:
                rrect(d, x0, ya, x1, yb, 18, fill=(40, 40, 40))
                if y >= top and y + rowh - 20 <= bot:
                    rrect(d, x0 + 20, y + 22, x0 + 190, y + 62, 10, fill=R)
                    text_c(d, x0 + 105, y + 42, "URGENTE", "Black", 22, C, bg=R)
                    d.line([S(x0 + 20), S(y + 95), S(x1 - 40 - (k % 3) * 40), S(y + 95)], fill=(110, 110, 110), width=S(12))
        y += rowh; k += 1

def gauge(d, cx, cy, r, level, label, col):
    """Medidor semicircular 0..1."""
    d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], 180, 360, fill=(60, 60, 60), width=S(40))
    if level > 0.005:
        d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], 180, 180 + 180 * level, fill=col, width=S(40))
    a = math.pi + math.pi * level
    d.line([S(cx), S(cy), S(cx + math.cos(a) * r * 0.75), S(cy + math.sin(a) * r * 0.75)], fill=C, width=S(12))
    circle(d, cx, cy, 18, fill=C)
    text_c(d, cx, cy + 70, label[0], "Black", 34, C)
    text_c(d, cx, cy + 112, label[1], "Black", 34, col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 250, "¿MIRÁS NOTICIAS", 128, C, dur=0.2)
    pop_line(d, t, 0.15, 540, 395, "MALAS SIN PARAR?", 128, Y, dur=0.2)
    e = back(prog(t, 0.3, 0.4))
    if e > 0.02:
        news_feed(d, t, 540, 820, 420 * e, 560 * e, speed=220)
    slide_line(d, t, 1.8, 540, 1200, "una tragedia, y no podés dejar de mirar", 46, C, kind="SemiBold", dy=25)
    pill(d, t, 2.4, 540, 1330, 940, "OJO: TE PEGA MÁS DE LO QUE CREÉS", fill=R, ink=C, size=40, h=100)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 240, "4.675 ADULTOS", 140, C)
    slide_line(d, lt, 0.3, 540, 355, "EE.UU., tras el atentado de Boston (2013)", 42, C, kind="SemiBold", dy=25)
    # grilla de personas que se va llenando
    n = int(clamp((lt - 0.4) / 1.4) * 40)
    for k in range(n):
        x = 190 + (k % 8) * 100
        y = 560 + (k // 8) * 120
        person(d, x, y, 110, C if k % 7 else Y)
    pop_line(d, lt, 2.0, 540, 1250, "¿CUÁNTAS HORAS POR DÍA", 90, C)
    pop_line(d, lt, 2.25, 540, 1360, "MIRASTE LA COBERTURA?", 90, Y)
    slide_line(d, lt, 2.6, 540, 1460, SRC, 28, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 240, "6 HORAS O MÁS", 140, C)
    slide_line(d, lt, 0.3, 540, 350, "por día (tele, redes, videos, radio)", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.3, 0.35))
    if e > 0.02:
        clock(d, 540, 650, 190 * e, prog(lt, 0.4, 1.6), turns=6, fill_deg=90)
    sx, sy = shake(lt, 2.2, 0.3, 14)
    stamp(d, lt, 2.0, 540 + sx, 1030 + sy, 330, 110, "9 VECES MÁS", fill=R, ink=C, size=130)
    slide_line(d, lt, 2.4, 540, 1200, "probable tener estrés agudo alto", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.55, 540, 1270, "que los que miraron menos de 1,5 h", 46, Y, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1350, SRC, 28, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 240, "Y LO MÁS RARO:", 130, C)
    q1 = ease_out(prog(lt, 0.5, 0.9))
    q2 = ease_out(prog(lt, 1.0, 1.0))
    if q1 > 0:
        gauge(d, 290, 650, 190, 0.35 * q1, ("ESTUVO EN", "EL LUGAR"), Y)
    if q2 > 0:
        sx, _ = shake(lt, 1.9, 0.4, 8)
        gauge(d, 790 + sx, 650, 190, 0.9 * q2, ("6+ H DE", "PANTALLA"), R)
    pop_line(d, lt, 2.0, 540, 1010, "MIRARLO TANTO SE ASOCIÓ", 86, C)
    pop_line(d, lt, 2.25, 540, 1120, "CON MÁS ESTRÉS QUE ESTAR AHÍ", 80, R)
    slide_line(d, lt, 2.6, 540, 1230, "más que los que estuvieron en la maratón o cerca", 38, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.75, 540, 1300, SRC, 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 240, "CADA HORA SUMA", 140, C)
    slide_line(d, lt, 0.3, 540, 350, "más horas mirando, más síntomas de estrés", 44, C, kind="SemiBold", dy=25)
    labs = ["-1,5 H", "1,5-3 H", "3-6 H", "6+ H"]
    for k in range(4):
        q = ease_out(prog(lt, 0.5 + k * 0.35, 0.4))
        if q <= 0: continue
        x = 180 + k * 240
        h = (k + 1) * 110 * q
        col = mix(Y, R, k / 3)
        rrect(d, x - 85, 980 - h, x + 85, 980, 14, fill=col)
        text_c(d, x, 1030, labs[k], "Black", 34, C)
    pop_line(d, lt, 2.1, 540, 1180, "VERLO UNA Y OTRA VEZ", 96, C)
    pop_line(d, lt, 2.3, 540, 1285, "NO SUMA NADA", 110, Y)
    slide_line(d, lt, 2.7, 540, 1385, "\"no es productivo y puede hacer daño\"", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.85, 540, 1445, "Holman (UC Irvine), 2013", 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 270, "INFORMATE", 150, C)
    slide_line(d, lt, 0.3, 540, 415, "Y DESPUÉS CORTÁ", 130, Y)
    q = 1 - ease_in_out(prog(lt, 0.9, 0.4))
    toggle_row(d, 110, 560, "Noticias sin parar", q)
    pop_line(d, lt, 1.5, 540, 880, "¿TE PASA SEGUIDO?", 120, C)
    slide_line(d, lt, 1.9, 540, 1000, "si te angustia, hablalo con alguien", 46, Y, kind="SemiBold", dy=25)
    pill(d, lt, 2.2, 540, 1140, 600, "COMENTÁ: SÍ O NO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop"); ev(0.3, "pop", 0.2)
for k in range(5): ev(0.8 + k * 0.2, "swipe", 0.1 * k - 0.2)
ev(1.8, "tap"); ev(2.4, "buzz"); ev(2.45, "pop")
ev(4.1, "tap"); ev(4.3, "tap", 0.3)
for k in range(10): ev(4.45 + k * 0.14, "pop", -0.5 + k * 0.1)
ev(6.0, "pop", -0.2); ev(6.25, "pop", 0.2); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "tap", 0.3); ev(8.35, "pop")
for k in range(12): ev(8.45 + k * 0.13, "tick", 0.2)
ev(9.8, "whoosh"); ev(10.0, "stamp"); ev(10.2, "thump"); ev(10.4, "tap"); ev(10.55, "tap"); ev(10.7, "tap")
ev(12.1, "tap"); ev(12.5, "tick", -0.4); ev(13.0, "tick", 0.4); ev(13.9, "buzz", 0.4); ev(14.0, "pop", -0.2); ev(14.25, "thump", 0.2); ev(14.6, "tap"); ev(14.75, "tap")
ev(16.1, "tap"); ev(16.3, "tap", 0.3)
for k in range(4): ev(16.5 + k * 0.35, "pop", -0.45 + k * 0.3)
ev(18.1, "pop", -0.2); ev(18.3, "pop", 0.2); ev(18.7, "tap"); ev(18.85, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.9, "toggle"); ev(21.5, "pop"); ev(21.9, "tap"); ev(22.2, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
