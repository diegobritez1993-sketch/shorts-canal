"""Short 2026-12-28 20:00 — Chicos y pantallas.
¿Tu hijo aprende las letras en la tablet? Escribir a mano vs. teclear y el circuito de la lectura.
Fuentes: James y Engelhardt, "The effects of handwriting experience on functional brain development
in pre-literate children", Trends in Neuroscience and Education 1(1), 2012 (Indiana Univ.; PMC4274624);
Longcamp, Zerbato-Poudou y Velay, Acta Psychologica 2005 (vía APS Observer "Getting It in Writing").
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC1 = "James y Engelhardt, Trends Neurosci. Educ. 2012 (Indiana)"
SRC2 = "Longcamp y otros, Acta Psychologica 2005 (vía APS)"

def pencil(d, cx, cy, s, rot, col=Y, ink=K):
    """Lápiz rotado (rot en radianes); la punta queda en (cx, cy)."""
    ca, sa = math.cos(rot), math.sin(rot)
    def P(x, y): return (S(cx + x * ca - y * sa), S(cy + x * sa + y * ca))
    w = s * 0.11
    d.polygon([P(0, 0), P(s * 0.2, -w), P(s * 0.2, w)], fill=(230, 190, 140))
    d.polygon([P(0, 0), P(s * 0.07, -w * 0.35), P(s * 0.07, w * 0.35)], fill=ink)
    d.polygon([P(s * 0.2, -w), P(s * 0.9, -w), P(s * 0.9, w), P(s * 0.2, w)], fill=col)
    d.polygon([P(s * 0.9, -w), P(s * 1.0, -w), P(s * 1.0, w), P(s * 0.9, w)], fill=R)

def key(d, cx, cy, s, txt, pressed=0.0):
    off = s * 0.06 * pressed
    rrect(d, cx - s / 2, cy - s / 2 + s * 0.06, cx + s / 2, cy + s / 2 + s * 0.06, s * 0.14, fill=(60, 60, 60))
    rrect(d, cx - s / 2, cy - s / 2 + off, cx + s / 2, cy + s / 2 + off - s * 0.04, s * 0.14, fill=C)
    text_c(d, cx, cy + off - s * 0.02, txt, "A", s * 0.55, K, bg=C)

def brain_side(d, cx, cy, s, col, lit=0.0):
    """Cerebro de perfil; lit 0..1 enciende una zona (abajo a la izquierda)."""
    d.ellipse([S(cx - s * 0.5), S(cy - s * 0.36), S(cx + s * 0.5), S(cy + s * 0.3)], fill=col)
    d.ellipse([S(cx + s * 0.05), S(cy + s * 0.08), S(cx + s * 0.38), S(cy + s * 0.34)], fill=mix(col, K, 0.25))
    w = int(S(max(3, s * 0.03)))
    for (a, b, c_, e) in [(-0.35, -0.25, 0.0, 0.05), (-0.05, -0.32, 0.3, -0.02), (-0.4, 0.0, -0.1, 0.2)]:
        d.arc([S(cx + a * s), S(cy + b * s), S(cx + c_ * s), S(cy + e * s + s * 0.15)], 200, 340, fill=mix(col, K, 0.4), width=w)
    if lit > 0:
        for k in range(3):
            circle(d, cx - s * 0.18, cy + s * 0.1, s * (0.09 + k * 0.06) * lit, fill=None, outline=mix(col, Y, 1 - k * 0.3), width=int(max(3, s * 0.025)))
        circle(d, cx - s * 0.18, cy + s * 0.1, s * 0.09 * lit, fill=Y)

def b1(d, t):
    # una "A" que se va dibujando con el lápiz
    p = ease_in_out(prog(t, 0.05, 1.3))
    pts = [(380, 700), (540, 300), (700, 700)]
    seg = p * 2.4
    w = S(34)
    tip = pts[0]
    for i in range(2):
        q = clamp(seg - i)
        if q <= 0: continue
        a, b = pts[i], pts[i + 1]
        tip = (lerp(a[0], b[0], q), lerp(a[1], b[1], q))
        d.line([S(a[0]), S(a[1]), S(tip[0]), S(tip[1])], fill=C, width=w)
    q = clamp(seg - 2) / 0.4 if seg > 2 else 0
    if q > 0:
        x1 = lerp(450, 630, clamp(q))
        d.line([S(450), S(540), S(x1), S(540)], fill=C, width=w)
        tip = (x1, 540)
    pencil(d, tip[0], tip[1], 260, -0.9)
    pop_line(d, t, 0.2, 540, 900, "¿TU HIJO APRENDE", 125, C)
    pop_line(d, t, 0.5, 540, 1050, "LAS LETRAS", 150, C)
    pop_line(d, t, 0.85, 540, 1210, "EN LA TABLET?", 160, Y)
    slide_line(d, t, 1.8, 540, 1370, "ojo: el lápiz hace algo que la tecla no", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 270, "LO PROBARON CON", 110, C)
    pop_line(d, lt, 0.35, 540, 420, "CHICOS DE 4 Y 5 AÑOS", 105, Y)
    slide_line(d, lt, 0.7, 540, 530, "que todavía no sabían leer", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 1.0, 540, 620, "practicaron letras de 3 maneras:", 44, C, kind="SemiBold", dy=20)
    cols = [(220, "A MANO"), (540, "CALCANDO"), (860, "TECLEANDO")]
    for i, (x, lab) in enumerate(cols):
        e = back(prog(lt, 1.3 + i * 0.4, 0.35))
        if e <= 0.02: continue
        rrect(d, x - 150 * e, 760, x + 150 * e, 1180, 40, fill=K2)
        if i == 0:
            pencil(d, x - 60, 1010, 220 * e, -0.9)
        elif i == 1:
            for k in range(7):
                circle(d, x - 70 + k * 22, 960 + (k % 2) * 0, 7 * e, fill=G)
            for k in range(6):
                circle(d, x - 60 + k * 24, 1040 - abs(k - 2.5) * 30, 7 * e, fill=G)
            pencil(d, x - 10, 990, 160 * e, -0.9, col=C)
        else:
            key(d, x, 980, 160 * e, "A", pressed=1.0 if (lt * 3) % 1 < 0.3 and lt > 2.3 else 0)
        text_c(d, x, 1240, lab, "A", 64, C if i else Y)
    slide_line(d, lt, 2.8, 540, 1420, SRC1, 32, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 280, "DESPUÉS, RESONANCIA", 96, C)
    slide_line(d, lt, 0.35, 540, 405, "MAGNÉTICA", 120, C)
    slide_line(d, lt, 0.6, 540, 510, "mientras miraban letras en una pantalla", 42, C, kind="SemiBold", dy=20)
    e = back(prog(lt, 0.8, 0.4))
    if e > 0.02:
        # escáner: anillo grande con camilla
        circle(d, 540, 900, 300 * e, fill=K2, outline=C, width=14)
        circle(d, 540, 900, 170 * e, fill=K)
        rrect(d, 540 - 420 * e, 1060, 540 + 420 * e, 1100, 20, fill=G)
        brain_side(d, 540, 900, 230 * e, C)
    # línea de barrido
    if lt > 1.3:
        y = 650 + ((lt - 1.3) * 400) % 500
        d.line([S(250), S(y), S(830), S(y)], fill=mix(K, Y, 0.7), width=S(6))
    pill(d, lt, 2.2, 540, 1300, 640, "¿QUÉ SE ENCENDIÓ?", fill=Y, ink=K, size=46, h=100)
    slide_line(d, lt, 2.7, 540, 1440, SRC1, 32, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "EL CIRCUITO", 130, C)
    slide_line(d, lt, 0.35, 540, 420, "DE LA LECTURA", 130, Y)
    labs = ["A MANO", "CALCANDO", "TECLEANDO"]
    for i, lab in enumerate(labs):
        e = back(prog(lt, 0.6 + i * 0.25, 0.35))
        if e <= 0.02: continue
        x = 200 + i * 340
        lit = ease_out(prog(lt, 1.5, 0.5)) if i == 0 else 0
        brain_side(d, x, 720, 250 * e, C if i == 0 else (90, 90, 90), lit=lit)
        text_c(d, x, 900, lab, "A", 56, Y if i == 0 else G)
        if i > 0 and lt > 1.8:
            ban(d, x, 720, 120, ease_out(prog(lt, 1.8 + i * 0.15, 0.3)), width=16)
    stamp(d, lt, 2.0, 540, 1120, 300, 110, "SOLO A MANO", fill=Y, ink=K, size=110)
    slide_line(d, lt, 2.5, 540, 1300, "se activó al ver las letras que habían escrito a mano", 38, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1430, SRC1, 32, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "OTRO ESTUDIO:", 120, C)
    slide_line(d, lt, 0.4, 540, 400, "preescolares que practicaron a mano", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 0.6, 540, 460, "reconocieron mejor las letras", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 0.8, 540, 520, "que los que practicaron tecleando", 44, C, kind="SemiBold", dy=20)
    # balanza: lápiz pesa más que tecla
    tilt = 0.18 * ease_out(prog(lt, 1.3, 0.6))
    cx, cy = 540, 820
    ca, sa = math.cos(tilt), math.sin(tilt)
    lx, ly = cx - 300 * ca, cy - 300 * (-sa)
    rx, ry = cx + 300 * ca, cy + 300 * (-sa)
    e = ease_out(prog(lt, 1.0, 0.3))
    if e > 0:
        d.polygon([(S(cx), S(cy)), (S(cx - 60), S(cy + 330)), (S(cx + 60), S(cy + 330))], fill=G)
        d.line([S(lx), S(ly), S(rx), S(ry)], fill=C, width=S(16))
        circle(d, cx, cy, 22, fill=C)
        rrect(d, lx - 120, ly + 20, lx + 120, ly + 50, 15, fill=Y)
        rrect(d, rx - 120, ry + 20, rx + 120, ry + 50, 15, fill=(90, 90, 90))
        pencil(d, lx - 90, ly + 5, 190, 0.0)
        key(d, rx, ry - 50, 110, "A")
    pop_line(d, lt, 1.8, 540, 1260, "GANÓ EL LÁPIZ", 140, Y)
    slide_line(d, lt, 2.3, 540, 1390, "ojo: son estudios chicos, pero apuntan para el mismo lado", 36, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1500, SRC2, 32, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "ANTES DE LA TABLET,", 104, C)
    slide_line(d, lt, 0.35, 540, 440, "UN LÁPIZ", 150, Y)
    e = back(prog(lt, 0.5, 0.35))
    if e > 0.02:
        rrect(d, 540 - 300 * e, 560, 540 + 300 * e, 900, 30, fill=C)
        for k in range(4):
            d.line([S(540 - 260 * e), S(620 + k * 70), S(540 + 260 * e), S(620 + k * 70)], fill=(200, 200, 230), width=S(4))
    pw = ease_out(prog(lt, 0.9, 0.7))
    if pw > 0:
        # letras torcidas que aparecen
        for i, ch in enumerate("MAMÁ"):
            if pw * 4 > i:
                text_c(d, 360 + i * 120, 740 + (i % 2) * 18, ch, "Black", 110, (40, 60, 160), bg=C)
    slide_line(d, lt, 1.3, 540, 990, "letras en papel, aunque salgan torcidas", 44, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.7, 540, 1150, "¿TU HIJO USA", 125, C)
    pop_line(d, lt, 1.95, 540, 1290, "LÁPIZ O TABLET?", 140, Y)
    slide_line(d, lt, 2.4, 540, 1420, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
for k in range(6): ev(0.05 + k * 0.22, "rustle", -0.2 + k * 0.08)
ev(0.2, "pop"); ev(0.5, "pop", 0.2); ev(0.85, "thump"); ev(1.8, "tap")
ev(4.1, "tap"); ev(4.35, "pop"); ev(4.7, "tap"); ev(5.0, "tap")
ev(5.3, "pop", -0.4); ev(5.7, "pop", 0); ev(6.1, "pop", 0.4)
for k in range(5): ev(6.3 + k * 0.33, "click", 0.4)
ev(8.1, "tap"); ev(8.35, "tap"); ev(8.6, "tap"); ev(8.8, "thump")
for k in range(4): ev(9.3 + k * 1.25, "tick", 0)
ev(10.2, "pop")
ev(12.1, "tap"); ev(12.35, "tap"); ev(12.6, "pop", -0.4); ev(12.85, "pop"); ev(13.1, "pop", 0.4); ev(13.5, "shimmer", -0.4)
ev(13.95, "click"); ev(14.1, "click", 0.4); ev(13.8, "whoosh"); ev(14.0, "stamp"); ev(14.5, "tap")
ev(16.1, "tap"); ev(16.4, "tap"); ev(16.6, "tap"); ev(16.8, "tap"); ev(17.0, "pop"); ev(17.3, "thump"); ev(17.8, "pop"); ev(18.3, "tap")
ev(20.1, "tap"); ev(20.35, "pop"); ev(20.5, "rustle")
for i in range(4): ev(20.9 + i * 0.17, "rustle", -0.3 + i * 0.2)
ev(21.3, "tap"); ev(21.7, "pop"); ev(21.95, "thump"); ev(22.4, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
