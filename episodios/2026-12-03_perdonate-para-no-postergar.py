"""Short 2026-12-03 20:00 — Mente y emociones: perdonarte por postergar te hace postergar menos.
Fuente: Wohl, Pychyl y Bennett, "I forgive myself, now I can study: How self-forgiveness for procrastinating can reduce
future procrastination", Personality and Individual Differences 48(7), 2010 (Carleton University, Canadá).
134 universitarios de primer año, dos rondas de parciales; los que se perdonaron por haber postergado el 1.º postergaron
menos antes del 2.º y tuvieron menos emociones negativas entre exámenes (BPS Research Digest; blog de Pychyl en
Psychology Today, feb. 2010: "self-forgiveness reduces procrastination by reducing negative emotions"; el efecto se vio
en los que más habían postergado). Sin cifras de efecto (las fuentes no las dan).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def exam_sheet(d, cx, cy, w, h, label, col=C, check=0.0):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, fill=col)
    text_c(d, cx, cy - h / 2 + 50, "PARCIAL", "Black", 40, K, bg=col)
    text_c(d, cx, cy - h / 2 + 130, label, "A", 100, R, bg=col)
    for k in range(4):
        y = cy - h / 2 + 230 + k * 52
        if y > cy + h / 2 - 30: break
        circle(d, cx - w / 2 + 45, y, 12, outline=(120, 120, 120), width=4)
        d.line([S(cx - w / 2 + 75), S(y), S(cx + w / 2 - 35 - (k % 2) * 40), S(y)], fill=(150, 150, 150), width=S(8))

def speech(d, cx, cy, w, h, col, tail=-1):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 34, fill=col)
    tx = cx + tail * w * 0.25
    d.polygon([(S(tx - 30), S(cy + h / 2 - 5)), (S(tx + 30), S(cy + h / 2 - 5)), (S(tx + tail * 10), S(cy + h / 2 + 55))], fill=col)

def calendar(d, cx, cy, s, t, mark):
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, 26, fill=C)
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy - s / 2 + s * 0.24, 26, fill=R)
    d.rectangle([S(cx - s / 2), S(cy - s / 2 + s * 0.14), S(cx + s / 2), S(cy - s / 2 + s * 0.24)], fill=R)
    for k in range(12):
        r_, c_ = divmod(k, 4)
        x = cx - s / 2 + s * 0.15 + c_ * s * 0.233
        y = cy - s / 2 + s * 0.37 + r_ * s * 0.2
        crossed = k < mark
        circle(d, x, y, s * 0.06, fill=(200, 200, 200) if not crossed else R)

def cycle(d, cx, cy, r, t, labels, cols):
    """Ciclo de 3 nodos con un punto que gira."""
    n = len(labels)
    for i in range(n):
        a0 = -math.pi / 2 + i * math.tau / n
        a1 = a0 + math.tau / n
        d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], math.degrees(a0) + 22, math.degrees(a1) - 22, fill=G, width=S(10))
        ax, ay = cx + math.cos(a1 - 0.38) * r, cy + math.sin(a1 - 0.38) * r
        tang = a1 - 0.38 + math.pi / 2
        pts = [(ax + math.cos(tang) * 26, ay + math.sin(tang) * 26),
               (ax + math.cos(tang + 2.5) * 22, ay + math.sin(tang + 2.5) * 22),
               (ax + math.cos(tang - 2.5) * 22, ay + math.sin(tang - 2.5) * 22)]
        d.polygon([(S(x), S(y)) for x, y in pts], fill=G)
    a = -math.pi / 2 + t * 2.2
    circle(d, cx + math.cos(a) * r, cy + math.sin(a) * r, 18, fill=Y)
    for i, (lab, col) in enumerate(zip(labels, cols)):
        a0 = -math.pi / 2 + i * math.tau / n
        x, y = cx + math.cos(a0) * r, cy + math.sin(a0) * r
        rrect(d, x - 150, y - 45, x + 150, y + 45, 45, fill=col)
        text_c(d, x, y, lab, "Black", 34, K if col != R else C, bg=col)

def b1(d, t):
    # gancho: pregunta gigante desde el cuadro 1 + calendario que se va tachando
    pop_line(d, t, 0.0, 540, 250, "¿DEJASTE TODO", 150, C, dur=0.2)
    pop_line(d, t, 0.1, 540, 410, "PARA ÚLTIMO MOMENTO?", 96, Y, dur=0.2)
    e = back(prog(t, 0.3, 0.35))
    if e > 0.02:
        calendar(d, 540, 820, 480 * e, t, int(clamp((t - 0.8) / 1.6) * 11))
    pop_line(d, t, 2.0, 540, 1220, "Y ENCIMA TE RETÁS", 120, R)
    slide_line(d, t, 2.5, 540, 1350, "ojo: eso te hace postergar más", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    pop_line(d, lt, 0.1, 540, 260, "134", 200, Y)
    slide_line(d, lt, 0.35, 540, 410, "UNIVERSITARIOS DE PRIMER AÑO", 82, C)
    for i, (x, lab) in enumerate(((330, "1"), (750, "2"))):
        p = ease_out(prog(lt, 0.7 + i * 0.4, 0.45))
        if p > 0:
            exam_sheet(d, x, 760 + (1 - p) * 300, 330, 460, lab)
    pill(d, lt, 1.7, 540, 1080, 760, "LOS SIGUIERON EN 2 RONDAS", fill=Y, ink=K, size=40, h=96)
    slide_line(d, lt, 2.1, 540, 1210, "cuánto postergaban y cómo se trataban", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1290, "Wohl, Pychyl y Bennett, Carleton Univ. (Canadá),", 28, G, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.45, 540, 1330, "Personality and Individual Differences, 2010", 28, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 250, "DESPUÉS DEL 1.º", 120, C)
    slide_line(d, lt, 0.3, 540, 360, "midieron cuánto se perdonaba cada uno", 44, C, kind="SemiBold", dy=25)
    e1 = back(prog(lt, 0.6, 0.35))
    if e1 > 0.02:
        speech(d, 540, 620, 860 * e1, 220 * e1, R, tail=-1)
        if e1 > 0.8:
            text_c(d, 540, 620, "¡SOS UN DESASTRE!", "A", 95, C, bg=R)
    e2 = back(prog(lt, 1.4, 0.35))
    if e2 > 0.02:
        speech(d, 540, 960, 860 * e2, 250 * e2, Y, tail=1)
        if e2 > 0.8:
            text_c(d, 540, 925, "LA PIFIÉ.", "A", 90, K, bg=Y)
            text_c(d, 540, 1010, "la próxima arranco antes", "Bold", 46, K, bg=Y)
    pop_line(d, lt, 2.2, 540, 1260, "¿QUÉ PASÓ EN EL 2.º?", 105, Y)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 250, "LOS QUE SE", 120, C)
    slide_line(d, lt, 0.25, 540, 380, "PERDONARON", 150, Y)
    # flecha que baja: postergar menos (sin cifras)
    p = ease_in_out(prog(lt, 0.5, 0.8))
    if p > 0:
        x0, y0, x1, y1 = 260, 560, 820, 880
        xe, ye = lerp(x0, x1, p), lerp(y0, y1, p)
        d.line([S(x0), S(y0), S(xe), S(ye)], fill=Y, width=S(30))
        ang = math.atan2(y1 - y0, x1 - x0)
        tip = [(xe + math.cos(ang) * 50, ye + math.sin(ang) * 50),
               (xe + math.cos(ang + 2.4) * 60, ye + math.sin(ang + 2.4) * 60),
               (xe + math.cos(ang - 2.4) * 60, ye + math.sin(ang - 2.4) * 60)]
        d.polygon([(S(x), S(y)) for x, y in tip], fill=Y)
    sx, sy = shake(lt, 1.5, 0.3, 14)
    stamp(d, lt, 1.3, 540 + sx, 1080 + sy, 460, 100, "POSTERGARON MENOS", fill=Y, ink=K, size=100)
    slide_line(d, lt, 1.9, 540, 1240, "antes del 2.º parcial", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.1, 540, 1310, "y se sintieron menos mal entre examen y examen", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.3, 540, 1380, "Wohl, Pychyl y Bennett, 2010", 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "¿POR QUÉ?", 140, C)
    slide_line(d, lt, 0.3, 540, 370, "LA CULPA TE HACE ESQUIVAR", 92, R)
    e = ease_out(prog(lt, 0.5, 0.4))
    if e > 0.02:
        cycle(d, 540, 800, 260 * e, lt, ["TE SENTÍS MAL", "LA ESQUIVÁS", "POSTERGÁS"], [R, C, Y])
    slide_line(d, lt, 1.9, 540, 1200, "perdonarte baja el malestar", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.1, 540, 1270, "y te deja volver a intentarlo", 50, Y, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.3, 540, 1350, "se vio sobre todo en los que más habían postergado", 32, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 270, "EL TRUCO: DECITE", 120, C)
    slide_line(d, lt, 0.3, 540, 400, "\"LA PIFIÉ, ARRANCO YA\"", 110, Y)
    slide_line(d, lt, 0.5, 540, 510, "perdonarte no es hacerte el distraído:", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.6, 540, 565, "es dar vuelta la página y empezar", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.8, 540, 640, "si la culpa no te suelta nunca, hablalo con alguien", 32, G, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.6, 540, 900, "¿Y VOS?", 150, C)
    pop_line(d, lt, 1.8, 540, 1060, "¿TE RETÁS O TE PERDONÁS?", 100, Y)
    pill(d, lt, 2.3, 540, 1220, 480, "COMENTÁ ABAJO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.1, "pop", 0.2); ev(0.3, "pop")
for k in range(11): ev(0.8 + (k + 1) * 1.6 / 11, "tick", -0.4 + (k % 4) * 0.25)
ev(2.0, "thump"); ev(2.5, "tap")
ev(4.1, "thump"); ev(4.35, "tap"); ev(4.7, "rustle", -0.3); ev(5.1, "rustle", 0.3); ev(5.7, "pop"); ev(6.1, "tap"); ev(6.4, "tap")
ev(8.1, "tap"); ev(8.3, "tap"); ev(8.6, "buzz", -0.2); ev(9.4, "pop", 0.2); ev(10.2, "pop")
ev(12.1, "tap"); ev(12.25, "pop"); ev(12.5, "swipe"); ev(13.3, "stamp"); ev(13.5, "thump"); ev(13.9, "tap"); ev(14.1, "tap")
ev(16.1, "pop"); ev(16.3, "tap"); ev(16.5, "whoosh")
for k in range(3): ev(16.6 + k * 0.15, "pop", -0.4 + k * 0.4)
ev(17.9, "tap"); ev(18.1, "shimmer"); ev(18.3, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "tap"); ev(20.6, "tap"); ev(20.8, "tap")
ev(21.6, "pop", -0.2); ev(21.8, "pop", 0.2); ev(22.3, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
