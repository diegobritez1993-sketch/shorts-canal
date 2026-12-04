"""Short 2026-12-04 15:00 — Cómo te enganchan las apps: avisos agrupados 3 veces al día.
Fuente: Fitz, Kushlev, Jagannathan, Lewis, Paliwal y Ariely, "Batching smartphone notifications can improve well-being",
Computers in Human Behavior 101 (2019) 89-94 (resumen de los autores en Springer Nature Communities; Georgia Tech Work21).
Más de 200 personas en India, 2 semanas, 4 grupos al azar: avisos normales / cada hora / 3 veces al día (9, 15 y 21 h) / sin avisos.
3 veces al día: más felices, más productivos, menos estresados, más atentos y desbloqueaban menos el celu.
Cada hora: casi sin beneficios. Sin avisos: MÁS ansiosos (y no desbloqueaban menos). Sin cifras de efecto (las fuentes no las dan).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Fitz, Kushlev, Ariely et al., Computers in Human Behavior 2019"

def notif(d, cx, cy, w, p, col=C, dot=R):
    """Tarjetita de notificación (rect + punto + 2 rayitas)."""
    if p <= 0.02: return
    e = back(p)
    ww, hh = w * e, w * 0.32 * e
    rrect(d, cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2, hh * 0.3, fill=K2, outline=col, width=4)
    circle(d, cx - ww / 2 + hh * 0.5, cy, hh * 0.22, fill=dot)
    d.line([S(cx - ww / 2 + hh), S(cy - hh * 0.15), S(cx + ww * 0.35), S(cy - hh * 0.15)], fill=col, width=int(S(max(2, hh * 0.1))))
    d.line([S(cx - ww / 2 + hh), S(cy + hh * 0.17), S(cx + ww * 0.15), S(cy + hh * 0.17)], fill=G, width=int(S(max(2, hh * 0.1))))

def check(d, cx, cy, s, p, col=GREEN):
    if p <= 0: return
    pts = [(cx - s * 0.45, cy), (cx - s * 0.12, cy + s * 0.33), (cx + s * 0.5, cy - s * 0.35)]
    if p < 0.5:
        q = p / 0.5
        d.line([S(pts[0][0]), S(pts[0][1]), S(lerp(pts[0][0], pts[1][0], q)), S(lerp(pts[0][1], pts[1][1], q))], fill=col, width=int(S(s * 0.16)))
    else:
        q = (p - 0.5) / 0.5
        d.line([S(pts[0][0]), S(pts[0][1]), S(pts[1][0]), S(pts[1][1]), S(lerp(pts[1][0], pts[2][0], q)), S(lerp(pts[1][1], pts[2][1], q))],
               fill=col, width=int(S(s * 0.16)), joint="curve")

def b1(d, t):
    # gancho: celu vibrando con avisos que llueven
    pop_line(d, t, 0.0, 540, 250, "¿Y SI TU CELU", 140, C, dur=0.2)
    pop_line(d, t, 0.15, 540, 400, "TE AVISARA", 140, C, dur=0.2)
    pop_line(d, t, 0.3, 540, 560, "SOLO 3 VECES AL DÍA?", 112, Y, dur=0.22)
    buzz = 1.0 if t < 2.6 else 0.0
    phone(d, 540, 1120, 380, 640, buzz=buzz, t=t)
    for k in range(6):
        notif(d, 540, 900 + k * 95, 300, prog(t, 0.5 + k * 0.28, 0.25))
    slide_line(d, t, 2.7, 540, 1560, "lo probaron con más de 200 personas", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 250, "4 GRUPOS, 2 SEMANAS", 115, C)
    slide_line(d, lt, 0.3, 540, 360, "una app manejaba cuándo les llegaban los avisos", 38, C, kind="SemiBold", dy=25)
    rows = [("AVISOS NORMALES", "como siempre", C), ("CADA HORA", "todos juntos, en punto", C),
            ("3 VECES AL DÍA", "9, 15 y 21 h", Y), ("SIN AVISOS", "solo en la bandeja", C)]
    for i, (lab, sub, col) in enumerate(rows):
        y = 500 + i * 220
        p = prog(lt, 0.6 + i * 0.35, 0.3)
        if p <= 0: continue
        e = ease_out(p)
        x0 = 110 + (1 - e) * 600
        rrect(d, x0, y, x0 + 860, y + 180, 40, fill=K2, outline=col if col == Y else None, width=6)
        text_c(d, x0 + 90, y + 90, str(i + 1), "A", 100, col)
        text_l(d, x0 + 180, y + 65, lab, "A", 64, col)
        text_l(d, x0 + 180, y + 130, sub, "SemiBold", 36, G if col == C else C)
    slide_line(d, lt, 2.2, 540, 1470, "más de 200 personas en India, al azar", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1540, SRC, 28, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "EN VEZ DE GOTEO", 125, C)
    slide_line(d, lt, 0.3, 540, 390, "UN PAQUETE", 125, Y)
    # línea de tiempo del día: puntos dispersos que se juntan en 3 paquetes
    y0 = 1000
    d.line([S(110), S(y0), S(970), S(y0)], fill=G, width=S(6))
    for h, lab in ((9, "9 H"), (15, "15 H"), (21, "21 H")):
        x = 110 + (h - 6) / 18 * 860
        d.line([S(x), S(y0 - 30), S(x), S(y0 + 30)], fill=C, width=S(5))
        text_c(d, x, y0 + 80, lab, "A", 56, Y)
    rnd = random.Random(4)
    gather = ease_in_out(prog(lt, 1.0, 1.2))
    for k in range(27):
        hx = rnd.uniform(6.5, 23.5)
        tgt = (9, 15, 21)[k % 3]
        x = 110 + (lerp(hx, tgt, gather) - 6) / 18 * 860
        stack = (k // 3)
        y = lerp(y0 - 70 - rnd.uniform(0, 300), y0 - 55 - stack * 38, gather)
        a = prog(lt, 0.4 + k * 0.02, 0.2)
        if a > 0:
            circle(d, x, y, 18 * back(a), fill=mix(R, Y, gather))
    pop_line(d, lt, 2.2, 540, 1250, "3 MOMENTOS FIJOS", 110, C)
    slide_line(d, lt, 2.5, 540, 1370, "el resto del día, el celu en silencio", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1440, SRC, 28, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 250, "¿RESULTADO?", 140, Y)
    items = ["MÁS FELICES", "MÁS PRODUCTIVOS", "MENOS ESTRÉS", "MÁS ATENTOS"]
    for i, it in enumerate(items):
        y = 470 + i * 170
        t0 = 0.4 + i * 0.4
        p = prog(lt, t0, 0.3)
        if p > 0:
            circle(d, 190, y, 60 * back(p), fill=K2)
            check(d, 190, y, 70, prog(lt, t0 + 0.1, 0.25))
        if p > 0: text_l(d, 290 + (1 - ease_out(p)) * 80, y, it, "A", 92, mix(K, C, ease_out(p)))
    stamp(d, lt, 2.2, 540, 1250, 420, 95, "MENOS DESBLOQUEOS", fill=Y, ink=K, size=92)
    slide_line(d, lt, 2.6, 540, 1420, "vs. los que recibían avisos todo el tiempo", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1490, SRC, 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 250, "OJO: TAMPOCO ES", 120, C)
    slide_line(d, lt, 0.3, 540, 380, "APAGAR TODO", 130, Y)
    # tarjeta 1: cada hora
    p = prog(lt, 0.6, 0.3)
    if p > 0:
        e = back(p)
        rrect(d, 540 - 430 * e, 520, 540 + 430 * e, 760, 40, fill=K2)
        if p > 0.6:
            clock(d, 230, 640, 85, prog(lt, 0.7, 1.5), turns=2, fill_deg=0)
            text_l(d, 360, 600, "CADA HORA", "A", 72, C)
            text_l(d, 360, 680, "casi no cambió nada", "SemiBold", 40, G)
    # tarjeta 2: sin avisos → más ansiedad
    p = prog(lt, 1.3, 0.3)
    sx, sy = shake(lt, 1.7, 0.4, 14)
    if p > 0:
        e = back(p)
        rrect(d, 540 - 430 * e + sx, 820 + sy, 540 + 430 * e + sx, 1100 + sy, 40, fill=K2, outline=R, width=6)
        if p > 0.6:
            bell(d, 230 + sx, 965 + sy, 150, C)
            ban(d, 230 + sx, 960 + sy, 85, prog(lt, 1.5, 0.3), width=16)
            text_l(d, 360 + sx, 920 + sy, "SIN AVISOS", "A", 72, C)
            text_l(d, 360 + sx, 1005 + sy, "MÁS ANSIOSOS", "A", 72, R)
    pop_line(d, lt, 2.2, 540, 1270, "NI GOTEO NI CERO", 120, Y)
    slide_line(d, lt, 2.5, 540, 1390, "sin ningún aviso se sintieron peor, no mejor", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1460, SRC, 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 260, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 390, "AGRUPALOS", 150, Y)
    p = prog(lt, 0.6, 0.2)
    if p > 0:
        toggle_row(d, 110, 520, "Resumen de avisos", ease_out(prog(lt, 1.0, 0.3)), sub="buscalo en los ajustes del celu")
    slide_line(d, lt, 1.3, 540, 760, "llamadas y mensajes de tu gente, que pasen", 40, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.7, 540, 950, "¿LO PROBÁS", 130, C)
    pop_line(d, lt, 1.9, 540, 1090, "UNA SEMANA?", 130, Y)
    pill(d, lt, 2.3, 540, 1260, 560, "COMENTÁ: SÍ O NO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop", -0.2); ev(0.3, "pop", 0.2)
for k in range(6): ev(0.5 + k * 0.28, "buzz" if k % 2 == 0 else "pop", -0.3 + k * 0.12)
ev(2.7, "tap")
ev(4.1, "tap"); ev(4.3, "tap", 0.3)
for i in range(4): ev(4.6 + i * 0.35, "swipe", 0.3)
ev(6.2, "tap"); ev(6.4, "tap")
ev(8.1, "tap"); ev(8.3, "pop")
for k in range(9): ev(8.4 + k * 0.06, "click", -0.5 + k * 0.12)
ev(9.0, "whoosh"); ev(10.2, "thump"); ev(10.5, "tap"); ev(10.6, "tap", 0.3)
ev(12.1, "pop")
for i in range(4): ev(12.4 + i * 0.4, "ding", -0.3 + i * 0.2)
ev(14.0, "stamp"); ev(14.2, "thump"); ev(14.6, "tap"); ev(14.7, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.6, "pop", -0.2)
for k in range(5): ev(16.7 + k * 0.3, "tick", -0.3)
ev(17.3, "pop", 0.2); ev(17.5, "swipe"); ev(17.7, "buzz"); ev(17.75, "thump")
ev(18.2, "pop"); ev(18.5, "tap"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "tap"); ev(21.0, "toggle"); ev(21.3, "tap")
ev(21.7, "pop", -0.2); ev(21.9, "pop", 0.2); ev(22.3, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
