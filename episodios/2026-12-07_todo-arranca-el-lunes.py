"""Short 2026-12-07 15:00 — Curiosidades y hábitos: efecto "nuevo comienzo" (todo arranca el lunes).
Fuente: Dai, Milkman y Riis, "The Fresh Start Effect: Temporal Landmarks Motivate Aspirational Behavior",
Management Science 60(10), 2014 (Wharton, Univ. de Pensilvania).
Estudio 1 (Google, EE.UU.): búsquedas de "dieta" +14,4% al arrancar la semana, +82,1% al arrancar el año.
Estudio 2 (gimnasio universitario): probabilidad de ir +33,4% al arrancar la semana, +47,1% al arrancar el semestre.
Estudio 3 (stickK, +40.000 usuarios): compromisos de metas +145,3% al arrancar el año, +62,9% al arrancar la semana.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Dai, Milkman y Riis, Management Science, 2014"

def cal_page(d, cx, cy, w, h, top, big, col_top=R, ink=K, paper=C, scale=1.0, rot_y=0.0):
    """Hoja de calendario de escritorio."""
    w, h = w * scale, h * scale
    sh = 1.0 - abs(rot_y)  # aplastado vertical (efecto voltear)
    h2 = h * max(0.02, sh)
    y0, y1 = cy - h2 / 2, cy + h2 / 2
    rrect(d, cx - w / 2, y0, cx + w / 2, y1, 30 * scale, fill=paper)
    hb = h2 * 0.28
    rrect(d, cx - w / 2, y0, cx + w / 2, y0 + hb, 30 * scale, fill=col_top)
    d.rectangle([S(cx - w / 2), S(y0 + hb * 0.5), S(cx + w / 2), S(y0 + hb)], fill=col_top)
    if sh > 0.35:
        text_c(d, cx, y0 + hb / 2, top, "A", int(h * 0.15), C, bg=col_top)
        text_c(d, cx, y0 + hb + (h2 - hb) / 2, big, "A", int(h * 0.42 * sh), ink, bg=paper)
    for k in (-1, 1):  # anillos
        circle(d, cx + k * w * 0.25, y0, 16 * scale, fill=(90, 90, 90))

def bar(d, lt, t0, x, base, w, hmax, frac, col, val_txt, label):
    q = ease_out(prog(lt, t0, 0.7))
    if q <= 0: return
    h = hmax * frac * q
    rrect(d, x - w / 2, base - h, x + w / 2, base, 18, fill=col)
    text_c(d, x, base - h - 60, val_txt, "A", 84, col, alpha=clamp(q * 2))
    text_c(d, x, base + 50, label[0], "Black", 34, C)
    text_c(d, x, base + 92, label[1], "Black", 34, C)

def dumbbell(d, cx, cy, s, col=C, rot=0.0):
    ca, sa = math.cos(rot), math.sin(rot)
    def P(x, y): return (S(cx + x * ca - y * sa), S(cy + x * sa + y * ca))
    d.line([P(-s * 0.45, 0), P(s * 0.45, 0)], fill=col, width=int(S(s * 0.09)))
    for side in (-1, 1):
        for off, hh, ww in ((0.32, 0.34, 0.1), (0.45, 0.24, 0.08)):
            x = side * s * off
            pts = [P(x - s * ww / 2, -s * hh), P(x + s * ww / 2, -s * hh), P(x + s * ww / 2, s * hh), P(x - s * ww / 2, s * hh)]
            d.polygon(pts, fill=col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 260, "¿TODO ARRANCA", 140, C, dur=0.2)
    pop_line(d, t, 0.15, 540, 410, "EL LUNES?", 170, Y, dur=0.2)
    # calendario que pasa de DOMINGO a LUNES
    e = back(prog(t, 0.3, 0.4))
    if e > 0.02:
        f = prog(t, 1.2, 0.5)
        if f < 0.5:
            cal_page(d, 540, 820, 460, 520, "DOMINGO", "DOM", col_top=(90, 90, 90), scale=e, rot_y=f * 2)
        else:
            cal_page(d, 540, 820, 460, 520, "LUNES", "LUN", col_top=R, scale=e, rot_y=(1 - f) * 2)
    slide_line(d, t, 2.0, 540, 1200, "dieta, gimnasio, estudiar...", 48, C, kind="SemiBold", dy=25)
    pill(d, t, 2.5, 540, 1340, 960, "SE LLAMA EFECTO NUEVO COMIENZO", fill=Y, ink=K, size=40, h=100)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 240, "BÚSQUEDAS DE \"DIETA\"", 110, C)
    slide_line(d, lt, 0.3, 540, 345, "en Google, según el día", 46, C, kind="SemiBold", dy=25)
    base = 1180
    bar(d, lt, 0.5, 230, base, 210, 560, 0.42, (90, 90, 90), "NORMAL", ("UN DÍA", "CUALQUIERA"))
    bar(d, lt, 1.0, 540, base, 210, 560, 0.48, C, "+14,4%", ("ARRANCA", "LA SEMANA"))
    bar(d, lt, 1.6, 850, base, 210, 560, 0.77, Y, "+82,1%", ("ARRANCA", "EL AÑO"))
    slide_line(d, lt, 2.4, 540, 1420, "el 1.º de enero, casi el doble de interés", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1500, SRC, 28, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 240, "Y EL GIMNASIO...", 120, C)
    slide_line(d, lt, 0.3, 540, 345, "visitas al gimnasio de una universidad (EE.UU.)", 40, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        lift = abs(math.sin(lt * 4)) * 70
        dumbbell(d, 540, 640 - lift, 380 * e, col=C, rot=math.sin(lt * 4) * 0.08)
    for k, (t0, v, lab, col) in enumerate(((1.0, 33.4, ("AL ARRANCAR", "LA SEMANA"), C), (1.8, 47.1, ("AL ARRANCAR", "EL SEMESTRE"), Y))):
        q = ease_out(prog(lt, t0, 0.6))
        if q <= 0: continue
        y = 930 + k * 230
        rrect(d, 120, y - 90, 960, y + 90, 40, fill=K2)
        val = f"+{v * q:.1f}%".replace(".", ",")
        text_l(d, 170, y, val, "A", 110, col)
        text_l(d, 560, y - 24, lab[0], "Black", 38, C)
        text_l(d, 560, y + 26, lab[1], "Black", 38, col)
    slide_line(d, lt, 2.6, 540, 1460, SRC, 28, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 240, "¿POR QUÉ PASA?", 130, C)
    # la hoja vieja ("YO DE ANTES") se arranca y vuela; queda una en blanco
    e = back(prog(lt, 0.3, 0.35))
    if e > 0.02:
        cal_page(d, 540, 720, 440, 480, "NUEVO", "", col_top=Y, scale=e)
        q = ease_in_out(prog(lt, 1.2, 0.7))
        if q < 1:
            ox, oy = 520 * q, -260 * q
            cal_page(d, 540 + ox, 720 + oy, 440, 480, "YO DE ANTES", "", col_top=(90, 90, 90), scale=e * (1 - 0.4 * q))
            if q < 0.4:
                text_c(d, 540 + ox, 760 + oy, "ERRORES", "A", 80, R, alpha=1 - q * 2.5, bg=C)
    pop_line(d, lt, 1.6, 540, 1110, "UNA FECHA NUEVA SE SIENTE", 84, C)
    pop_line(d, lt, 1.85, 540, 1220, "COMO UNA PÁGINA EN BLANCO", 84, Y)
    slide_line(d, lt, 2.4, 540, 1340, "lo que falló queda en tu \"yo de antes\"", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1410, SRC, 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 240, "PROMESAS CON PLATA", 115, C)
    slide_line(d, lt, 0.3, 540, 345, "web de metas (stickK), más de 40.000 usuarios", 40, C, kind="SemiBold", dy=25)
    # firma de contrato
    e = back(prog(lt, 0.4, 0.35))
    if e > 0.02:
        rrect(d, 540 - 260 * e, 680 - 200 * e, 540 + 260 * e, 680 + 200 * e, 24, fill=C)
        if e > 0.9:
            for k in range(3):
                d.line([S(340), S(560 + k * 60), S(740), S(560 + k * 60)], fill=(170, 170, 170), width=S(12))
            q = prog(lt, 0.9, 0.6)
            pts = [(360 + 360 * u, 780 + math.sin(u * 14) * 22) for u in [i / 30 for i in range(int(31 * q))]]
            if len(pts) > 1:
                d.line([(S(x), S(y)) for x, y in pts], fill=K, width=S(8), joint="curve")
    sx, sy = shake(lt, 1.8, 0.3, 14)
    stamp(d, lt, 1.6, 540 + sx, 1080 + sy, 300, 110, "+145,3%", fill=R, ink=C, size=150)
    slide_line(d, lt, 2.2, 540, 1260, "más metas firmadas al arrancar el año", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1330, "y +62,9% al arrancar la semana", 44, Y, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1410, SRC, 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 290, "NO ESPERES A ENERO:", 110, C)
    slide_line(d, lt, 0.3, 540, 415, "ELEGÍ TU \"LUNES\"", 130, Y)
    slide_line(d, lt, 0.6, 540, 530, "un cumple, el 1.º del mes... o mañana", 44, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.3, 540, 850, "¿CUÁNTOS LUNES", 130, C)
    pop_line(d, lt, 1.5, 540, 990, "LLEVÁS ARRANCANDO?", 115, Y)
    pill(d, lt, 2.1, 540, 1170, 600, "COMENTÁ UN NÚMERO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop"); ev(0.3, "pop", 0.2); ev(1.2, "rustle"); ev(1.45, "click"); ev(2.0, "tap"); ev(2.5, "pop")
ev(4.1, "tap"); ev(4.3, "tap", 0.3)
ev(4.5, "pop", -0.4); ev(5.0, "pop", 0.0); ev(5.6, "thump", 0.4); ev(6.4, "tap"); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "tap", 0.3); ev(8.4, "thump", 0)
for k in range(5): ev(9.0 + k * 0.12, "tick", -0.3)
for k in range(5): ev(9.8 + k * 0.12, "tick", 0.3)
ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(13.2, "rustle"); ev(13.3, "swipe", 0.4); ev(13.6, "pop", -0.2); ev(13.85, "pop", 0.2); ev(14.4, "tap"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.3, "tap", 0.3); ev(16.4, "pop"); ev(16.9, "rustle", 0.2)
ev(17.4, "whoosh"); ev(17.6, "stamp"); ev(17.8, "thump"); ev(18.2, "tap"); ev(18.4, "tap"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "tap"); ev(21.3, "pop", -0.2); ev(21.5, "pop", 0.2); ev(22.1, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
