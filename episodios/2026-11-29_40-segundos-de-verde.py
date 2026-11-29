"""Short 2026-11-29 15:00 — Curiosidades y hábitos: micropausa verde de 40 segundos.
Fuente: Lee, Williams, Sargent, Williams y Johnson, "40-second green roof views sustain attention",
Journal of Environmental Psychology 42 (2015) — comunicado Univ. de Melbourne (EurekAlert 25/05/2015, ScienceDaily 26/05/2015).
150 estudiantes, tarea aburrida (apretar tecla con cada número salvo el 3), pausa de 40 s a mitad:
mitad miró un techo verde con flores, mitad un techo de cemento. Los del verde: significativamente menos errores
y mejor concentración en la 2.ª mitad. Sin cifras de errores (el comunicado no las da).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

LEAF = (60, 170, 80)
LEAF2 = (40, 120, 60)
CONC = (95, 95, 100)
PINK = (255, 120, 170)

def leaf(d, cx, cy, s, ang, col=LEAF):
    """Hoja: dos arcos (lente) rotados."""
    pts = []
    for k in range(21):
        u = k / 20
        x = (u - 0.5) * s
        y = math.sin(u * math.pi) * s * 0.28
        pts.append((x, y))
    for k in range(20, -1, -1):
        u = k / 20
        pts.append(((u - 0.5) * s, -math.sin(u * math.pi) * s * 0.28))
    ca, sa = math.cos(ang), math.sin(ang)
    d.polygon([(S(cx + x * ca - y * sa), S(cy + x * sa + y * ca)) for x, y in pts], fill=col)
    d.line([S(cx - s * 0.5 * ca), S(cy - s * 0.5 * sa), S(cx + s * 0.5 * ca), S(cy + s * 0.5 * sa)], fill=LEAF2, width=int(S(4)))

def flower(d, cx, cy, r, col=PINK):
    for k in range(5):
        a = k / 5 * math.tau
        circle(d, cx + math.cos(a) * r * 0.6, cy + math.sin(a) * r * 0.6, r * 0.5, fill=col)
    circle(d, cx, cy, r * 0.4, fill=Y)

def roof(d, x0, y0, x1, y1, green, p):
    """Vista por una ventana a un techo: green True = pradera con flores, False = cemento."""
    sky = (40, 60, 90)
    rrect(d, x0, y0, x1, y1, 30, fill=sky)
    hy = y0 + (y1 - y0) * 0.45
    # edificios del fondo
    rnd = random.Random(3)
    bx = x0 + 20
    while bx < x1 - 40:
        bw = rnd.uniform(40, 80); bh = rnd.uniform(60, 160)
        d.rectangle([S(bx), S(hy - bh), S(min(bx + bw, x1 - 20)), S(hy)], fill=(60, 70, 85))
        bx += bw + 12
    if green:
        d.rectangle([S(x0 + 8), S(hy), S(x1 - 8), S(y1 - 30)], fill=LEAF2)
        rnd = random.Random(7)
        for k in range(26):
            fx = rnd.uniform(x0 + 30, x1 - 30); fy = rnd.uniform(hy + 30, y1 - 60)
            sway = math.sin(p * 3 + k) * 4
            if k % 2: flower(d, fx + sway, fy, rnd.uniform(12, 20), PINK if k % 3 else Y)
            else: leaf(d, fx + sway, fy, rnd.uniform(30, 46), rnd.uniform(-1, 1), LEAF)
    else:
        d.rectangle([S(x0 + 8), S(hy), S(x1 - 8), S(y1 - 30)], fill=CONC)
        for k in range(1, 4):
            yy = hy + (y1 - 30 - hy) * k / 4
            d.line([S(x0 + 8), S(yy), S(x1 - 8), S(yy)], fill=(80, 80, 85), width=int(S(4)))
    rrect(d, x0, y0, x1, y1, 30, outline=C, width=10)
    mx = (x0 + x1) / 2
    d.line([S(mx), S(y0), S(mx), S(y1)], fill=C, width=S(8))
    d.line([S(x0), S(hy), S(x1), S(hy)], fill=C, width=S(8))

def b1(d, t):
    sx, sy = shake(t, 1.6, 0.35, 14)
    pop_line(d, t, 0.0, 540, 330, "¿TE CUESTA", 150, C, dur=0.25)
    pop_line(d, t, 0.2, 540, 490, "CONCENTRARTE?", 135, Y, dur=0.25)
    e = back(prog(t, 0.5, 0.45))
    if e > 0.02:
        for k in range(7):
            a = k / 7 * math.tau + t * 0.6
            leaf(d, 540 + math.cos(a) * 240 * e, 870 + math.sin(a) * 240 * e, 120 * e, a + 1.2)
        circle(d, 540, 870, 150 * e, fill=K2, outline=C, width=8)
        text_c(d, 540, 870, "40", "A", 160 * e, Y)
    pop_line(d, t, 1.4, 540 + sx, 1250 + sy, "PROBÁ ESTO", 130, C)
    pop_line(d, t, 1.6, 540 + sx, 1400 + sy, "40 SEGUNDOS", 150, Y)
    slide_line(d, t, 2.2, 540, 1530, "para despejar la cabeza", 50, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "UN EXPERIMENTO CON", 100, C)
    pop_line(d, lt, 0.35, 540, 440, "150 ESTUDIANTES", 140, Y)
    # 150 personitas en grilla 15 x 10, aparecen en ola
    for i in range(150):
        r_, c_ = divmod(i, 15)
        p = prog(lt, 0.6 + i * 0.008, 0.25)
        if p > 0:
            person(d, 120 + c_ * 60, 600 + r_ * 66, 56 * back(p), C if i % 15 < 15 else Y)
    slide_line(d, lt, 2.0, 540, 1330, "una tarea larga y aburrida", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.2, 540, 1400, "frente a la compu", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1490, "Univ. de Melbourne, J. Environmental Psychology 2015", 32, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "APRETAR UNA TECLA", 110, C)
    slide_line(d, lt, 0.3, 540, 420, "CON CADA NÚMERO...", 110, C)
    e = ease_out(prog(lt, 0.3, 0.4))
    if e > 0.01:
        x0, y0, x1, y1 = 240, 540, 840, 960
        rrect(d, x0, y0 + 200 * (1 - e), x1, y1, 30, fill=K2, outline=C, width=10)
        rrect(d, 500, y1, 580, y1 + 60, 6, fill=C)
        rrect(d, 400, y1 + 60, 680, y1 + 80, 10, fill=C)
        if lt > 0.7:
            seq = [7, 1, 9, 3, 5, 2, 8, 3, 6, 4]
            k = min(int((lt - 0.7) / 0.28), len(seq) - 1)
            n = seq[k]
            col = R if n == 3 else C
            ph = ((lt - 0.7) / 0.28) % 1
            text_c(d, 540, 750, str(n), "A", 260 * (1 + 0.15 * (1 - ph)), col, bg=K2)
            # tecla
            down = (n != 3) and ph < 0.35
            rrect(d, 380, 1120 + (12 if down else 0), 700, 1220 + (12 if down else 0), 24, fill=Y if down else (70, 70, 70))
            text_c(d, 540, 1170 + (12 if down else 0), "TECLA", "Black", 42, K if down else C, bg=Y if down else (70, 70, 70))
    pop_line(d, lt, 1.6, 540, 1370, "MENOS EL 3", 150, R)
    slide_line(d, lt, 2.0, 540, 1490, "cansa la atención a propósito", 48, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "A LA MITAD:", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "PAUSA DE 40 s", 140, Y)
    slide_line(d, lt, 0.5, 540, 530, "miraban un techo de la ciudad", 46, C, kind="SemiBold", dy=25)
    eL = ease_out(prog(lt, 0.6, 0.4)); eR = ease_out(prog(lt, 0.9, 0.4))
    if eL > 0.01:
        roof(d, 60 - 500 * (1 - eL), 640, 520 - 500 * (1 - eL), 1100, False, lt)
    if eR > 0.01:
        roof(d, 560 + 500 * (1 - eR), 640, 1020 + 500 * (1 - eR), 1100, True, lt)
    pop_line(d, lt, 1.2, 290, 1170, "CEMENTO", 70, G)
    pop_line(d, lt, 1.5, 790, 1170, "VERDE", 70, GREEN)
    slide_line(d, lt, 1.3, 290, 1240, "la mitad", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 1.6, 790, 1240, "la otra mitad", 40, C, kind="SemiBold", dy=20)
    # contador 40 -> 0
    p = prog(lt, 1.6, 2.2)
    if p > 0:
        donut(d, 540, 1460, 120, 1 - p, str(int(round(40 * (1 - p)))), col=GREEN)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "LOS QUE MIRARON", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "EL TECHO VERDE", 130, GREEN)
    stamp(d, lt, 0.9, 540, 660, 400, 110, "MENOS ERRORES", fill=Y, size=120)
    e = back(prog(lt, 1.5, 0.4))
    if e > 0.02:
        # tilde verde grande
        cx, cy, s = 540, 960, 150 * e
        circle(d, cx, cy, s, fill=GREEN)
        d.line([S(cx - s * 0.45), S(cy + s * 0.02), S(cx - s * 0.1), S(cy + s * 0.35), S(cx + s * 0.5), S(cy - s * 0.35)], fill=C, width=int(S(max(2, 28 * e))), joint="curve")
    pop_line(d, lt, 2.0, 540, 1210, "Y MÁS CONCENTRACIÓN", 100, C)
    slide_line(d, lt, 2.3, 540, 1320, "en la segunda mitad de la tarea", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1420, "Lee et al., Univ. de Melbourne, 2015", 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 300, "EL TRUCO:", 130, C)
    pop_line(d, lt, 0.25, 540, 450, "MICROPAUSA VERDE", 115, GREEN)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        # maceta con planta
        cx, cy = 540, 790
        d.polygon([(S(cx - 110 * e), S(cy + 40 * e)), (S(cx + 110 * e), S(cy + 40 * e)), (S(cx + 80 * e), S(cy + 200 * e)), (S(cx - 80 * e), S(cy + 200 * e))], fill=(200, 110, 60))
        for k, a in enumerate([-2.2, -1.6, -1.0, -2.7, -0.5]):
            sw = math.sin(lt * 2 + k) * 0.06
            leaf(d, cx + math.cos(a + sw) * 110 * e, cy + 20 * e + math.sin(a + sw) * 110 * e, 150 * e, a + sw)
    slide_line(d, lt, 0.8, 540, 1060, "mirá por la ventana, una planta", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.95, 540, 1125, "o una foto de naturaleza", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.5, 540, 1300, "¿TENÉS UNA PLANTA CERCA?", 92, Y)
    pill(d, lt, 2.0, 380, 1460, 240, "SÍ", fill=GREEN, ink=K, size=56, h=110)
    pill(d, lt, 2.15, 700, 1460, 240, "NO", fill=R, ink=C, size=56, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.5, "shimmer"); ev(0.6, "rustle")
ev(1.4, "pop", -0.2); ev(1.6, "thump"); ev(2.2, "tap")
ev(4.1, "tap"); ev(4.35, "thump")
for k in range(10): ev(4.6 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(6.0, "tap", -0.2); ev(6.2, "tap", 0.2); ev(6.4, "tap")
ev(8.1, "tap", -0.2); ev(8.3, "tap", 0.2)
seq = [7, 1, 9, 3, 5, 2, 8, 3, 6, 4]
for k, n in enumerate(seq):
    if 8.7 + k * 0.28 < 11.9:
        ev(8.7 + k * 0.28, "click" if n != 3 else "buzz", 0.15 if k % 2 else -0.15)
ev(9.6, "stamp"); ev(10.0, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(12.5, "tap")
ev(12.6, "swipe", -0.5); ev(12.9, "swipe", 0.5); ev(13.2, "pop", -0.3); ev(13.5, "pop", 0.3); ev(13.55, "rustle", 0.5)
for k in range(14): ev(13.6 + k * 0.155, "tick", 0.3 if k % 2 else -0.3)
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.75, "whoosh"); ev(16.9, "stamp")
ev(17.5, "ding"); ev(18.0, "pop"); ev(18.3, "tap"); ev(18.5, "tap")
ev(20.05, "tap"); ev(20.25, "pop"); ev(20.4, "rustle"); ev(20.8, "tap"); ev(20.95, "tap")
ev(21.5, "pop"); ev(22.0, "toggle", -0.3); ev(22.15, "toggle", 0.3)

if __name__ == "__main__":
    main(BEATS_EP)
