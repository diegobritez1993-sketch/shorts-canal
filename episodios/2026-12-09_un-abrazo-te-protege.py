"""Short 2026-12-09 20:00 — Mente y emociones.
¿Hace cuánto no das un abrazo? Abrazos, apoyo social y estrés frente al resfrío.
Fuente: Cohen, Janicki-Deverts, Turner y Doyle, "Does hugging provide stress-buffering social support?",
Psychological Science 2014 (comunicado Carnegie Mellon 17/12/2014; PMC4323947).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def virus(d, cx, cy, r, t, col=R):
    if r < 2: return
    for k in range(10):
        a = k / 10 * math.tau + t * 0.6
        x1, y1 = cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.35
        d.line([S(cx), S(cy), S(x1), S(y1)], fill=col, width=int(S(max(2, r * 0.12))))
        circle(d, x1, y1, r * 0.16, fill=col)
    circle(d, cx, cy, r, fill=col)
    for k in range(3):
        a = k * 2.1 + 0.4
        circle(d, cx + math.cos(a) * r * 0.45, cy + math.sin(a) * r * 0.45, r * 0.15, fill=mix(col, K, 0.4))

def shield(d, cx, cy, s, fills):
    """Escudo dividido en 3 franjas verticales; fills = lista de 3 colores."""
    w, h = s * 0.8, s
    for i, col in enumerate(fills):
        x0 = cx - w / 2 + i * w / 3
        x1 = x0 + w / 3
        top, mid = cy - h * 0.5, cy + h * 0.1
        pts = [(x0, top), (x1, top), (x1, mid), (x0, mid)]
        d.polygon([(S(x), S(y)) for x, y in pts], fill=col)
        # punta
        def bot(x):
            return mid + (h * 0.4) * (1 - abs(x - cx) / (w / 2))
        d.polygon([(S(x0), S(mid)), (S(x1), S(mid)), (S(x1), S(bot(x1))), (S(x0 + (x1 - x0) / 2), S(bot(x0 + (x1 - x0) / 2))), (S(x0), S(bot(x0)))], fill=col)
    for i in (1, 2):
        x = cx - w / 2 + i * w / 3
        d.line([S(x), S(cy - h * 0.5), S(x), S(cy + h * 0.5)], fill=K, width=S(10))

def thermo(d, cx, cy, h, level, col):
    rrect(d, cx - 40, cy - h / 2, cx + 40, cy + h / 2, 40, outline=C, width=10)
    circle(d, cx, cy + h / 2 + 30, 70, fill=col, outline=C, width=10)
    fill_h = (h - 40) * level
    rrect(d, cx - 20, cy + h / 2 - fill_h, cx + 20, cy + h / 2 + 30, 20, fill=col)
    for k in range(5):
        y = cy - h / 2 + 50 + k * (h - 80) / 4
        d.line([S(cx + 55), S(y), S(cx + 90), S(y)], fill=C, width=S(6))

def hug(d, cx, cy, s, col1, col2, q):
    """Dos personas que se acercan y se abrazan; q 0..1."""
    off = lerp(s * 0.55, s * 0.2, q)
    person(d, cx - off, cy, s, col1)
    person(d, cx + off, cy, s, col2)
    if q > 0.6:
        a = clamp((q - 0.6) / 0.4)
        r = s * 0.42
        d.arc([S(cx - r), S(cy - r * 0.2), S(cx + r), S(cy + r * 1.2)], 200, 340, fill=mix(K, col1, a), width=int(S(s * 0.07)))

def b1(d, t):
    q = ease_in_out(prog(t, 0.6, 1.2))
    hug(d, 540, 640, 380, C, Y, q)
    if q > 0.95:
        hb = 1 + 0.08 * math.sin(t * 9)
        heart(d, 540, 330, 130 * hb, R)
    pop_line(d, t, 0.0, 540, 1080, "¿HACE CUÁNTO", 140, C)
    pop_line(d, t, 0.15, 540, 1230, "NO DAS UN ABRAZO?", 130, Y)
    slide_line(d, t, 1.8, 540, 1400, "la ciencia lo midió con un virus", 48, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 250, "404 ADULTOS SANOS", 120, C)
    slide_line(d, lt, 0.3, 540, 370, "14 noches seguidas les preguntaron por teléfono", 40, C, kind="SemiBold", dy=25)
    # calendario 7x2
    for i in range(14):
        r, c = divmod(i, 7)
        x, y = 160 + c * 127, 560 + r * 140
        p = prog(lt, 0.6 + i * 0.09, 0.2)
        rrect(d, x - 52, y - 55, x + 52, y + 55, 16, fill=K2, outline=mix(K, C, 0.4), width=4)
        text_c(d, x, y - 26, str(i + 1), "Bold", 30, G)
        if p > 0:
            heart(d, x, y + 18, 60 * back(p), Y if i % 3 != 2 else R)
    pop_line(d, lt, 1.3, 540, 960, "¿TE ABRAZARON HOY?", 110, Y)
    pop_line(d, lt, 2.1, 540, 1110, "¿TE PELEASTE CON ALGUIEN?", 92, R)
    slide_line(d, lt, 2.6, 540, 1240, "amarillo = abrazo · rojo = pelea", 40, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 250, "DESPUÉS LES PUSIERON", 110, C)
    pop_line(d, lt, 0.3, 540, 390, "UN VIRUS DE RESFRÍO", 120, R)
    e = back(prog(lt, 0.5, 0.4))
    virus(d, 540, 760, 150 * e, lt)
    # cuarentena: marco que se cierra
    p = ease_out(prog(lt, 1.4, 0.5))
    if p > 0:
        rrect(d, 540 - 330 * p, 760 - 280 * p, 540 + 330 * p, 760 + 280 * p, 40, outline=Y, width=12)
    pill(d, lt, 1.9, 540, 1140, 620, "Y A CUARENTENA", fill=Y, ink=K, size=46, h=100)
    slide_line(d, lt, 2.4, 540, 1270, "para ver quién se enfermaba", 46, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 250, "SENTIRSE ACOMPAÑADO", 100, C)
    slide_line(d, lt, 0.3, 540, 380, "PROTEGIÓ DEL ESTRÉS", 105, Y)
    slide_line(d, lt, 0.5, 540, 480, "el de las peleas, que sube el riesgo de infección", 38, C, kind="SemiBold", dy=20)
    e = back(prog(lt, 0.6, 0.4))
    lit = prog(lt, 1.6, 0.3)
    if e > 0.02:
        r = 230 * e
        circle(d, 540, 800, r, fill=(60, 60, 60))
        if lit > 0:
            d.pieslice([S(540 - r), S(800 - r), S(540 + r), S(800 + r)], -90, -90 + 120 * lit, fill=Y)
        for a in (-90, 30, 150):
            ar = math.radians(a)
            d.line([S(540), S(800), S(540 + math.cos(ar) * r), S(800 + math.sin(ar) * r)], fill=K, width=S(10))
    if lit > 0:
        heart(d, 540 + math.cos(math.radians(-30)) * 120, 800 + math.sin(math.radians(-30)) * 120, 90 * back(lit), K)
    pop_line(d, lt, 2.0, 540, 1150, "LOS ABRAZOS:", 110, C)
    stamp(d, lt, 2.4, 540, 1310, 300, 95, "UN TERCIO", fill=Y, ink=K, size=130)
    slide_line(d, lt, 2.6, 540, 1460, "de ese efecto protector", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1540, "Cohen et al., Carnegie Mellon, Psychological Science 2014", 32, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "Y LOS QUE SE", 120, C)
    slide_line(d, lt, 0.3, 540, 380, "ENFERMARON...", 120, C)
    lvl = 0.85 - 0.5 * ease_in_out(prog(lt, 0.9, 1.2))
    e = ease_out(prog(lt, 0.4, 0.4))
    if e > 0.02:
        thermo(d, 540, 760, 460 * e, lvl * e, mix(Y, R, (lvl - 0.35) / 0.5))
    pop_line(d, lt, 1.8, 540, 1150, "MÁS ABRAZOS", 120, Y)
    pop_line(d, lt, 2.0, 540, 1290, "SÍNTOMAS MÁS LEVES", 110, C)
    slide_line(d, lt, 2.5, 540, 1420, "ojo: muestra una relación, no que un abrazo cure", 36, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 140, C)
    slide_line(d, lt, 0.3, 540, 490, "ABRAZÁ A ALGUIEN", 122, Y)
    slide_line(d, lt, 0.45, 540, 630, "DE CONFIANZA", 122, Y)
    q = ease_in_out(prog(lt, 0.6, 0.8))
    hug(d, 540, 900, 260, C, Y, q)
    slide_line(d, lt, 1.4, 540, 1120, "y si te sentís solo, hablalo con alguien", 44, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.9, 540, 1280, "¿A QUIÉN ABRAZÁS HOY?", 105, Y)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.15, "pop", 0.3); ev(0.6, "rustle"); ev(1.8, "thump"); ev(1.85, "shimmer")
ev(4.1, "tap"); ev(4.3, "tap", 0.2)
for i in range(14): ev(4.6 + i * 0.09, "tick", -0.4 + (i % 7) * 0.13)
ev(5.3, "pop"); ev(6.1, "buzz"); ev(6.15, "pop", 0.2); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "thump"); ev(8.5, "pop"); ev(9.4, "click"); ev(9.9, "pop"); ev(10.4, "tap")
ev(12.1, "tap"); ev(12.3, "tap"); ev(12.5, "tap", 0.2); ev(12.6, "pop"); ev(13.6, "ding")
ev(14.0, "pop"); ev(14.2, "whoosh"); ev(14.4, "stamp"); ev(14.8, "tap")
ev(16.1, "tap"); ev(16.3, "tap"); ev(16.4, "pop")
for k in range(8): ev(16.9 + k * 0.15, "tick", -0.3 if k % 2 else 0.3)
ev(17.8, "pop"); ev(18.0, "thump"); ev(18.5, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.6, "rustle"); ev(21.4, "tap"); ev(21.9, "pop"); ev(22.0, "shimmer")

if __name__ == "__main__":
    main(BEATS_EP)
