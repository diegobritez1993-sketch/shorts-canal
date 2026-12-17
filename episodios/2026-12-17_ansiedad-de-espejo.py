"""Short 2026-12-17 20:00 — ¿Te agotan las videollamadas? Ansiedad de espejo.
Pilar: Mente y emociones.
Fuente: Fauville, Luo, Queiroz, Hancock y Bailenson (Stanford), encuesta a 10.322 personas (feb.-mar. 2021),
SSRN 13/04/2021; comunicado Stanford News 13/04/2021 "Zoom fatigue is worse for women":
13,8% de las mujeres vs 5,5% de los hombres se sienten "muy" o "extremadamente" agotados tras videollamadas
(~1 de cada 7 vs ~1 de cada 20). Causas: verse a uno mismo todo el tiempo ("ansiedad de espejo"),
sentirse atrapado en el cuadro de la cámara, reuniones largas y sin pausas. Consejo: ocultar la vista propia.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def face(d, cx, cy, s, col=C, look=0.0, worried=0.0):
    """Carita simple: cabeza + hombros, ojos que miran hacia 'look' (-1..1)."""
    d.pieslice([S(cx - s * 0.55), S(cy + s * 0.25), S(cx + s * 0.55), S(cy + s * 1.2)], 180, 360, fill=col)
    circle(d, cx, cy, s * 0.36, fill=col)
    for sx in (-1, 1):
        ex, ey = cx + sx * s * 0.13 + look * s * 0.05, cy - s * 0.03
        circle(d, ex, ey, s * 0.045, fill=K)
        if worried > 0:
            d.line([S(ex - s * 0.07), S(ey - s * 0.1 - sx * s * 0.03 * worried), S(ex + s * 0.07), S(ey - s * 0.1 + sx * s * 0.03 * worried)],
                   fill=K, width=int(S(max(2, s * 0.025))))
    mw = s * 0.12
    if worried > 0.5:
        d.arc([S(cx - mw), S(cy + s * 0.12), S(cx + mw), S(cy + s * 0.26)], 200, 340, fill=K, width=int(S(max(2, s * 0.03))))
    else:
        d.arc([S(cx - mw), S(cy + s * 0.04), S(cx + mw), S(cy + s * 0.18)], 20, 160, fill=K, width=int(S(max(2, s * 0.03))))

def tile(d, x0, y0, w, h, col, inner, hl=False):
    rrect(d, x0, y0, x0 + w, y0 + h, 22, fill=K2, outline=Y if hl else (60, 60, 60), width=8 if hl else 4)
    d.rectangle([S(x0 + 8), S(y0 + 8), S(x0 + w - 8), S(y0 + h - 8)], fill=None)
    face(d, x0 + w / 2, y0 + h * 0.45, h * 0.55, inner)

def b1(d, t):
    # grilla de videollamada 3x3; la de "VOS" crece
    cols = [(150, 190, 240), (240, 170, 140), (170, 220, 160), (230, 200, 120), C, (200, 160, 230), (140, 210, 210), (240, 150, 180), (190, 190, 190)]
    grow = ease_in_out(prog(t, 1.6, 0.8))
    for i in range(9):
        e = back(prog(t, 0.0 + i * 0.04, 0.35))
        if e <= 0.02: continue
        gx, gy = i % 3, i // 3
        w, h = 300 * e, 220 * e
        x0 = 75 + gx * 320 + (300 - w) / 2
        y0 = 140 + gy * 240 + (220 - h) / 2
        if i == 4:
            k = grow
            w2, h2 = lerp(w, 640, k), lerp(h, 470, k)
            x0, y0 = lerp(x0, 220, k), lerp(y0, 210, k)
            if k < 0.99 or True:
                pass
            tile(d, x0, y0, w2, h2, C, C, hl=True)
            if k > 0.6:
                pill(d, t, 2.1, x0 + w2 / 2, y0 + h2 - 40, 160, "VOS", fill=Y, ink=K, size=36, h=60)
        elif grow < 0.6:
            tile(d, x0, y0, w, h, cols[i], cols[i])
    pop_line(d, t, 0.0, 540, 990, "¿TE AGOTAN", 160, C)
    pop_line(d, t, 0.2, 540, 1160, "LAS VIDEOLLAMADAS?", 112, Y)
    slide_line(d, t, 1.2, 540, 1310, "y no sabés bien por qué", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "STANFORD", 150, C)
    slide_line(d, lt, 0.3, 540, 440, "ENCUESTÓ A", 110, C)
    n = int(10322 * ease_out(prog(lt, 0.5, 1.4)))
    if lt > 0.5:
        text_c(d, 540, 680, fmt_num(n), "A", 260, Y)
    pop_line(d, lt, 1.9, 540, 880, "PERSONAS", 120, C)
    # filita de personitas
    for k in range(12):
        e = back(prog(lt, 2.0 + k * 0.04, 0.3))
        if e > 0.02:
            person(d, 100 + k * 80, 1080, 90 * e, mix(G, C, 0.5))
    slide_line(d, lt, 2.6, 540, 1240, "después de usar videollamadas", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1310, "Stanford, 2021", 36, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "TERMINAN", 120, C)
    pop_line(d, lt, 0.3, 540, 420, "MUY AGOTADOS", 150, R)
    # mujeres: 1 de 7
    slide_line(d, lt, 0.8, 540, 600, "1 DE CADA 7 MUJERES", 95, Y)
    for k in range(7):
        e = back(prog(lt, 1.0 + k * 0.06, 0.3))
        if e > 0.02:
            person(d, 180 + k * 120, 790, 130 * e, R if k == 0 else (90, 90, 90))
    slide_line(d, lt, 1.8, 540, 970, "1 DE CADA 20 HOMBRES", 95, C)
    for k in range(20):
        e = back(prog(lt, 2.0 + k * 0.025, 0.25))
        if e > 0.02:
            cx = 135 + (k % 10) * 90
            cy = 1130 + (k // 10) * 110
            person(d, cx, cy, 85 * e, R if k == 0 else (90, 90, 90))
    slide_line(d, lt, 2.8, 540, 1340, "13,8% vs. 5,5% · Fauville y otros, Stanford 2021", 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "¿EL CULPABLE?", 130, C)
    pop_line(d, lt, 0.4, 540, 420, "TU PROPIA CARA", 140, Y)
    # espejo ovalado con tu cara que se pone nerviosa
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        cx, cy = 540, 800
        rx, ry = 230 * e, 290 * e
        d.ellipse([S(cx - rx - 20), S(cy - ry - 20), S(cx + rx + 20), S(cy + ry + 20)], fill=(150, 120, 70))
        d.ellipse([S(cx - rx), S(cy - ry), S(cx + rx), S(cy + ry)], fill=(40, 52, 66))
        wor = ease_in_out(prog(lt, 1.2, 0.8))
        face(d, cx, cy - 40 * e, 330 * e, C, worried=wor)
        # brillo del espejo
        d.line([S(cx - rx * 0.6), S(cy - ry * 0.4), S(cx - rx * 0.3), S(cy - ry * 0.7)], fill=(90, 110, 130), width=S(12))
    stamp(d, lt, 1.8, 540, 1200, 420, 85, "ANSIEDAD DE ESPEJO", fill=R, ink=C, size=84)
    slide_line(d, lt, 2.3, 540, 1340, "mirarte todo el rato te puede hacer sentir mal", 44, C, kind="SemiBold", dy=25)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "Y ENCIMA", 120, C)
    pop_line(d, lt, 0.3, 540, 420, "TE SENTÍS ATRAPADO", 125, Y)
    slide_line(d, lt, 0.5, 540, 520, "quieto para no salirte del cuadro", 44, C, kind="SemiBold", dy=25)
    # cuadro de cámara que se achica alrededor de la persona
    sq = ease_in_out(prog(lt, 0.8, 1.2))
    cx, cy = 540, 840
    w = lerp(520, 330, sq); h = lerp(380, 300, sq)
    face(d, cx, cy - 20, 240, C, look=math.sin(lt * 6) * sq)
    for (sx, sy) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = cx + sx * w / 2, cy + sy * h / 2
        d.line([S(x), S(y), S(x - sx * 70), S(y)], fill=R, width=S(12))
        d.line([S(x), S(y), S(x), S(y - sy * 70)], fill=R, width=S(12))
    if lt > 0.8 and int(lt * 3) % 2 == 0:
        circle(d, cx + w / 2 - 40, cy - h / 2 + 40, 14, fill=R)
    pill(d, lt, 2.0, 540, 1150, 760, "REUNIONES LARGAS", fill=K2, ink=C, size=44, h=96)
    pill(d, lt, 2.3, 540, 1270, 760, "Y SIN PAUSAS", fill=K2, ink=C, size=44, h=96)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "EL TRUCO:", 140, C)
    pop_line(d, lt, 0.3, 540, 450, "OCULTÁ TU VISTA", 130, Y)
    q = ease_in_out(prog(lt, 0.9, 0.35))
    if lt > 0.5:
        toggle_row(d, 110, 600, "Ocultar mi vista", q, sub="los demás te siguen viendo")
    slide_line(d, lt, 1.4, 540, 880, "y hacé pausas entre llamadas", 44, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.8, 540, 1080, "¿TE MIRÁS MÁS A VOS", 102, C)
    pop_line(d, lt, 2.0, 540, 1215, "QUE AL RESTO?", 125, Y)
    slide_line(d, lt, 2.4, 540, 1340, "sí o no, contame", 46, C, kind="SemiBold", dy=25)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
for k in range(9): ev(0.0 + k * 0.04, "tap", -0.4 + k * 0.1)
ev(0.0, "pop"); ev(0.2, "thump"); ev(1.2, "tap"); ev(1.6, "swipe"); ev(2.1, "pop")
ev(4.1, "tap"); ev(4.3, "tap", 0.2)
for k in range(12): ev(4.5 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(5.9, "thump"); ev(6.0, "pop")
for k in range(6): ev(6.0 + k * 0.08, "tap", -0.5 + k * 0.2)
ev(6.6, "tap"); ev(6.8, "tap", 0.2)
ev(8.1, "tap"); ev(8.3, "thump"); ev(8.8, "pop", -0.2)
for k in range(7): ev(9.0 + k * 0.06, "tap", -0.4 + k * 0.12)
ev(9.0, "ding", -0.3); ev(9.8, "pop", 0.2)
for k in range(10): ev(10.0 + k * 0.05, "tick", -0.4 + k * 0.09)
ev(10.0, "ding", 0.3); ev(10.8, "tap")
ev(12.1, "tap"); ev(12.4, "thump"); ev(12.5, "shimmer"); ev(13.6, "stamp"); ev(14.3, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.5, "tap")
for k in range(4): ev(16.8 + k * 0.3, "click", -0.3 if k % 2 else 0.3)
ev(18.0, "pop", -0.2); ev(18.3, "pop", 0.2)
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.9, "toggle"); ev(21.4, "tap"); ev(21.8, "pop", -0.2); ev(22.0, "thump"); ev(22.4, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
