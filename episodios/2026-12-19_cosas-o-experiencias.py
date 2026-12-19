"""Short 2026-12-19 20:00 — Curiosidades y hábitos (dinero): ¿Una cosa o una salida? ¿Qué te hace más feliz?

Fuente: Van Boven y Gilovich, "To Do or to Have? That Is the Question",
Journal of Personality and Social Psychology 85(6), 2003 (Estudio 1: 97 universitarios, felicidad 7,51 vs 6,62 sobre 9;
Estudio 2: encuesta nacional EE.UU., 1.279 personas: 57% eligió la experiencia, 34% la cosa).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Van Boven y Gilovich, J. Pers. Soc. Psychol., 2003"


def bag(d, cx, cy, s, col=C, ink=K):
    """Bolsa de compras genérica."""
    d.arc([S(cx - s * 0.2), S(cy - s * 0.62), S(cx + s * 0.2), S(cy - s * 0.18)], 180, 360, fill=col, width=int(S(max(4, s * 0.05))))
    d.polygon([(S(cx - s * 0.42), S(cy - s * 0.38)), (S(cx + s * 0.42), S(cy - s * 0.38)),
               (S(cx + s * 0.5), S(cy + s * 0.5)), (S(cx - s * 0.5), S(cy + s * 0.5))], fill=col)
    circle(d, cx - s * 0.2, cy - s * 0.25, s * 0.04, fill=ink)
    circle(d, cx + s * 0.2, cy - s * 0.25, s * 0.04, fill=ink)


def ticket(d, cx, cy, s, col=Y, ink=K, rot=0.0):
    """Entrada / pasaje genérico (rectángulo con muescas y estrella)."""
    w, h = s, s * 0.5
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, s * 0.06, fill=col)
    circle(d, cx - w / 2, cy, h * 0.18, fill=K)
    circle(d, cx + w / 2, cy, h * 0.18, fill=K)
    for k in range(6):
        y = cy - h * 0.38 + k * h * 0.15
        d.line([S(cx + w * 0.2), S(y), S(cx + w * 0.2), S(y + h * 0.07)], fill=ink, width=int(S(max(3, s * 0.015))))
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        r = s * 0.14 if k % 2 == 0 else s * 0.06
        pts.append((S(cx - w * 0.12 + math.cos(a) * r), S(cy + math.sin(a) * r)))
    d.polygon(pts, fill=ink)


def b1(d, t):
    pop_line(d, t, 0.0, 540, 320, "¿QUÉ TE HACE", 140, C)
    pop_line(d, t, 0.2, 540, 485, "MÁS FELIZ?", 160, Y)
    e1 = back(prog(t, 0.5, 0.4)); e2 = back(prog(t, 0.8, 0.4))
    sw = math.sin(t * 2.5) * 8
    if e1 > 0.02: bag(d, 300, 860 + sw, 300 * e1)
    if e2 > 0.02: ticket(d, 780, 860 - sw, 330 * e2)
    pop_line(d, t, 1.3, 540, 860, "O", 110, G)
    slide_line(d, t, 1.6, 300, 1100, "UNA COSA", 80, C)
    slide_line(d, t, 1.8, 780, 1100, "UNA SALIDA", 80, Y)
    slide_line(d, t, 2.5, 540, 1300, "la ciencia ya lo midió", 50, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 300, "LE PREGUNTARON A", 110, C)
    n = int(1279 * ease_out(prog(lt, 0.4, 1.4)))
    if lt > 0.4:
        sx, sy = shake(lt, 1.8, 0.3, 14)
        text_c(d, 540 + sx, 470 + sy, fmt_num(n), "A", 210, Y)
        text_c(d, 540, 610, "PERSONAS EN EE.UU.", "A", 80, C, alpha=clamp((lt - 0.6) * 3))
    # cuadrícula de personitas
    for i in range(24):
        p = prog(lt, 0.6 + i * 0.05, 0.25)
        if p > 0:
            col, row = i % 8, i // 8
            person(d, 190 + col * 100, 790 + row * 130, 95 * back(p), C if (i % 3) else Y)
    slide_line(d, lt, 2.0, 540, 1240, "qué compra hecha para ser felices", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.15, 540, 1300, "los hizo más felices", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1400, FUENTE, 34, G, kind="SemiBold", dy=20)


def bar(d, x, y, w, h, frac, col, label, pct):
    rrect(d, x, y, x + w, y + h, h / 2, fill=K2)
    if frac > 0.02:
        rrect(d, x, y, x + max(h, w * frac), y + h, h / 2, fill=col)
    text_l(d, x, y - 50, label, "Bold", 46, C)
    text_c(d, x + w - 70, y - 50, pct, "A", 70, col)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "EL RESULTADO", 130, C)
    a = ease_out(prog(lt, 0.6, 1.4))
    b = ease_out(prog(lt, 0.6, 1.0))
    if lt > 0.4:
        bar(d, 110, 620, 860, 110, 0.57 * a, Y, "la experiencia", f"{int(round(57 * a))}%")
        bar(d, 110, 900, 860, 110, 0.34 * b, (150, 150, 150), "la cosa", f"{int(round(34 * b))}%")
    stamp(d, lt, 2.4, 540, 1190, 430, 95, "GANA LA SALIDA", fill=Y, ink=K, size=110)
    slide_line(d, lt, 2.8, 540, 1340, "el resto no supo elegir", 44, C, kind="SemiBold", dy=25)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 300, "¿POR QUÉ?", 140, C)
    # la bolsa se apaga, la entrada brilla
    fade = ease_in_out(prog(lt, 0.8, 1.2))
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        bag(d, 300, 720, 260 * e, col=mix(C, (60, 60, 60), fade))
        for k in range(5, 0, -1):
            circle(d, 780, 720, 120 + k * 22 * fade, fill=mix(K, Y, 0.05 * (6 - k) * fade))
        ticket(d, 780, 720, 300 * e)
    pop_line(d, lt, 1.4, 540, 1000, "LA COSA SE GASTA", 110, (170, 170, 170))
    pop_line(d, lt, 1.9, 540, 1140, "EL RECUERDO NO", 130, Y)
    slide_line(d, lt, 2.4, 540, 1270, "lo contás y con el tiempo", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.55, 540, 1330, "lo recordás cada vez más lindo", 46, C, kind="SemiBold", dy=25)


def meter(d, cx, y, val, col, label):
    """Escala vertical de 1 a 9."""
    h = 520; w = 140
    rrect(d, cx - w / 2, y, cx + w / 2, y + h, 30, fill=K2)
    fh = (h - 24) * val / 9
    if val > 0.05:
        rrect(d, cx - w / 2 + 12, y + h - 12 - fh, cx + w / 2 - 12, y + h - 12, 22, fill=col)
    text_c(d, cx, y - 70, f"{val:.1f}".replace(".", ","), "A", 110, col)
    text_c(d, cx, y + h + 60, label, "Bold", 44, C)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 300, "Y CON ESTUDIANTES", 120, C)
    slide_line(d, lt, 0.3, 540, 420, "\"¿cuánto te alegra pensar en esa compra?\"", 42, C, kind="SemiBold", dy=25)
    a = ease_out(prog(lt, 0.6, 1.4))
    if lt > 0.5:
        meter(d, 330, 640, 7.51 * a, Y, "experiencia")
        meter(d, 750, 640, 6.62 * a, (150, 150, 150), "cosa")
    pill(d, lt, 2.2, 540, 1400, 560, "PUNTAJE DE 1 A 9", fill=C, ink=K, size=40, h=90)
    slide_line(d, lt, 2.5, 540, 1510, FUENTE + " (97 universitarios)", 30, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "LA PRÓXIMA,", 120, C)
    slide_line(d, lt, 0.25, 540, 455, "REGALÁ UN PLAN", 140, Y)
    slide_line(d, lt, 0.5, 540, 575, "una salida, un viaje, un recital", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        ticket(d, 540, 790, 320 * e)
    pop_line(d, lt, 1.2, 540, 1030, "¿Y VOS?", 130, C)
    pop_line(d, lt, 1.4, 540, 1160, "¿COSA O SALIDA?", 120, Y)
    pill(d, lt, 1.8, 540, 1300, 760, "CONTAME EN LOS COMENTARIOS", fill=C, ink=K, size=38, h=96)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.2, "thump"); ev(0.5, "rustle", -0.5); ev(0.8, "pop", 0.5); ev(1.3, "tap")
ev(1.6, "tap", -0.4); ev(1.8, "tap", 0.4); ev(2.5, "shimmer")
ev(4.1, "tap")
for k in range(10): ev(4.4 + k * 0.14, "tick", 0.3 if k % 2 else -0.3)
ev(5.8, "thump")
for i in range(0, 24, 3): ev(4.6 + i * 0.05, "pop", -0.4 + (i % 8) * 0.1)
ev(6.0, "tap"); ev(6.15, "tap", 0.2); ev(6.5, "tap", -0.2)
ev(8.1, "tap")
for k in range(10): ev(8.6 + k * 0.13, "tick", 0.3 if k % 2 else -0.3)
ev(10.25, "whoosh"); ev(10.4, "stamp"); ev(10.8, "tap")
ev(12.1, "pop"); ev(12.3, "pop", -0.4); ev(12.5, "pop", 0.4); ev(13.0, "shimmer", 0.4)
ev(13.4, "pop", -0.2); ev(13.9, "thump"); ev(14.4, "tap"); ev(14.55, "tap", 0.2)
ev(16.1, "tap"); ev(16.3, "tap", 0.2)
for k in range(12): ev(16.6 + k * 0.12, "tick", -0.4 if k % 2 else 0.4)
ev(18.0, "thump"); ev(18.2, "click"); ev(18.5, "tap", 0.2)
ev(20.1, "tap"); ev(20.25, "pop"); ev(20.5, "tap"); ev(20.6, "shimmer"); ev(21.2, "pop", -0.2); ev(21.4, "thump"); ev(21.8, "click")

if __name__ == "__main__":
    main(BEATS_EP)
