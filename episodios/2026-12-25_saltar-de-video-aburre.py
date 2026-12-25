"""Short 2026-12-25 20:00 — Mente y emociones: ¿saltás de video en video para no aburrirte? Te aburrís más.

Fuentes:
- Katy Y. Y. Tam y Michael Inzlicht (Univ. de Toronto), "Fast-forward to boredom: How switching behavior on digital
  media makes people more bored", Journal of Experimental Psychology: General, publicado online 19/08/2024.
  Comunicado APA (ago. 2024, "Fast-forwarding, switching between online videos may make you more bored"):
  más de 1.200 participantes (adultos de EE.UU. y universitarios de Toronto), 7 experimentos; la gente predijo
  que saltar entre videos aliviaría el aburrimiento; en un experimento: 10 min de un solo video vs 10 min pudiendo
  saltar entre 7 videos de 5 min; en otro: 10 min de un video vs un video de 50 min que podían adelantar/rebobinar
  durante 10 min -> saltar/adelantar aburrió más; ver un solo video resultó más satisfactorio, atrapante y con más
  sentido. Tam: "el cambio digital puede hacer que el contenido de los videos parezca sin sentido"; consejo:
  "concentrate en el contenido y minimizá el cambio", como en el cine. Limitación: varios experimentos con
  universitarios canadienses. (Muestras por estudio: PsyPost, ago. 2024.)
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Tam e Inzlicht, J. of Experimental Psychology: General, 2024"
BLUE = (90, 170, 255)
THUMBS = [R, BLUE, GREEN, Y, (200, 90, 255), (255, 140, 40), C]


def thumb(d, cx, cy, w, h, col):
    """Miniatura de video genérica: rectángulo de color con botón play."""
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, min(w, h) * 0.12, fill=col)
    r = min(w, h) * 0.2
    d.polygon([(S(cx - r * 0.6), S(cy - r)), (S(cx - r * 0.6), S(cy + r)), (S(cx + r), S(cy))], fill=K)


def gauge(d, cx, cy, r, val, label):
    """Medidor semicircular de aburrimiento (0..1)."""
    segs = [GREEN, Y, (255, 140, 40), R]
    for i, col in enumerate(segs):
        a0, a1 = 180 + i * 45, 180 + (i + 1) * 45
        d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], a0 + 1, a1 - 1, fill=col, width=int(S(r * 0.22)))
    a = math.radians(180 + 180 * val)
    d.line([S(cx), S(cy), S(cx + math.cos(a) * r * 0.85), S(cy + math.sin(a) * r * 0.85)], fill=C, width=S(14))
    circle(d, cx, cy, r * 0.1, fill=C)
    text_c(d, cx, cy + r * 0.3, label, "Black", int(r * 0.17), C)


def b1(d, t):
    # celular con miniaturas que pasan rapidísimo
    phone(d, 540, 1360, 470, 760, t=t)
    ph = t * 2.6
    for k in range(-1, 4):
        y = 1360 + ((k - (ph % 1)) * 300) - 150
        a = clamp((y - 1110) / 90) * clamp((1610 - y) / 90)
        if a > 0.02:
            thumb(d, 540, y, 360 * (0.8 + 0.2 * a), 230 * (0.8 + 0.2 * a), mix(K2, THUMBS[(k + int(ph)) % len(THUMBS)], a))
    # flecha de deslizar
    a = (t * 2.6) % 1
    if t > 0.6:
        yy = lerp(1600, 1150, ease_out(a))
        d.line([S(870), S(yy + 160), S(870), S(yy)], fill=Y, width=S(14))
        d.polygon([(S(840), S(yy + 10)), (S(900), S(yy + 10)), (S(870), S(yy - 40))], fill=Y)
    pop_line(d, t, 0.0, 540, 330, "¿SALTÁS DE VIDEO", 140, C)
    pop_line(d, t, 0.3, 540, 500, "EN VIDEO PARA", 140, C)
    pop_line(d, t, 0.6, 540, 690, "NO ABURRIRTE?", 165, Y)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "MÁS DE 1.200", 150, Y)
    slide_line(d, lt, 0.3, 540, 430, "PERSONAS", 120, C)
    slide_line(d, lt, 0.5, 540, 540, "en 7 experimentos (Universidad de Toronto)", 42, C, kind="SemiBold", dy=25)
    # grilla de personitas que se van llenando
    n = int(40 * ease_out(prog(lt, 0.5, 1.3)))
    for i in range(40):
        if i >= n: continue
        x = 150 + (i % 8) * 111
        y = 700 + (i // 8) * 105
        person(d, x, y, 85, C if i % 6 else Y)
    pop_line(d, lt, 2.0, 540, 1330, "ELLOS CREÍAN QUE", 105, C)
    pop_line(d, lt, 2.25, 540, 1450, "SALTAR LOS ALIVIABA", 105, GREEN)
    slide_line(d, lt, 2.6, 540, 1560, FUENTE, 30, G, kind="SemiBold", dy=20)


def bar_track(d, x0, y, w, segs, p, jump_t):
    """Barra de reproducción. segs: lista de colores (1 = un solo video)."""
    rrect(d, x0, y - 18, x0 + w, y + 18, 18, fill=(50, 50, 50))
    n = len(segs)
    sw = w / n
    filled = w * p
    for i, col in enumerate(segs):
        sx0 = x0 + i * sw
        sx1 = min(x0 + (i + 1) * sw, x0 + filled)
        if sx1 > sx0 + 8:
            rrect(d, sx0 + (3 if n > 1 else 0), y - 18, sx1 - (3 if n > 1 else 0), y + 18, 14, fill=col)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 270, "10 MINUTOS", 140, C)
    slide_line(d, lt, 0.3, 540, 390, "dos formas de mirar", 46, C, kind="SemiBold", dy=25)
    # opción A: un video entero
    e = ease_out(prog(lt, 0.4, 0.3))
    if e > 0.02:
        rrect(d, 80, 480, 1000, 820, 36, fill=K2)
        text_l(d, 130, 545, "A · UN SOLO VIDEO", "Black", 44, C)
        thumb(d, 230, 690, 190, 140, BLUE)
        bar_track(d, 360, 690, 590, [BLUE], prog(lt, 0.6, 3.2), 0)
    e2 = ease_out(prog(lt, 0.9, 0.3))
    if e2 > 0.02:
        rrect(d, 80, 870, 1000, 1210, 36, fill=K2)
        text_l(d, 130, 935, "B · 7 VIDEOS DE 5 MIN", "Black", 44, C)
        cur = int(lt * 3.5) % 7
        thumb(d, 230, 1080, 190, 140, THUMBS[cur])
        # saltos: el progreso cambia de golpe
        segs = THUMBS
        jp = ((lt * 3.5) % 1) * 0.3
        bar_track(d, 360, 1080, 590, segs, clamp((cur + jp) / 7), 0)
    slide_line(d, lt, 1.4, 540, 1290, "en B podían saltar cuando quisieran", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.6, 540, 1370, FUENTE, 30, G, kind="SemiBold", dy=20)
    pop_line(d, lt, 2.2, 540, 1530, "¿CUÁL ABURRIÓ MÁS?", 115, Y)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 270, "SALTAR", 150, C)
    sx, sy = shake(lt, 1.0, 0.35, 12)
    if lt > 0.8:
        stamp(d, lt, 0.8, 540, 450, 400, 105, "ABURRIÓ MÁS", fill=R, ink=C, size=125)
    e = back(prog(lt, 1.1, 0.35))
    if e > 0.02:
        v = lerp(0.15, 0.88, ease_out(prog(lt, 1.3, 0.9)))
        gauge(d, 540 + sx, 920 + sy, 290 * e, v, "ABURRIMIENTO")
    pop_line(d, lt, 2.1, 540, 1180, "Y ADELANTAR TAMBIÉN", 105, Y)
    # barra con adelantos a saltos
    if lt > 2.3:
        p = prog(lt, 2.3, 1.2)
        jumps = [0.0, 0.18, 0.41, 0.6, 0.83, 1.0]
        idx = min(int(p * 5), 4)
        pos = jumps[idx + 1] if (p * 5) % 1 > 0.5 else jumps[idx]
        bar_track(d, 160, 1320, 640, [C], pos, 0)
        text_c(d, 890, 1320, ">>", "A", 70, Y)
    slide_line(d, lt, 2.5, 540, 1430, "un video de 50 min que podían adelantar", 42, C, kind="SemiBold", dy=25)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 270, "¿POR QUÉ?", 150, Y)
    slide_line(d, lt, 0.3, 540, 430, "LO QUE VES", 125, C)
    slide_line(d, lt, 0.5, 540, 560, "PIERDE SENTIDO", 125, R)
    # pedacitos de video que se desarman
    rnd = random.Random(8)
    p = ease_in_out(prog(lt, 0.8, 1.6))
    for i in range(12):
        bx = 270 + (i % 4) * 180
        by = 770 + (i // 4) * 140
        ox = rnd.uniform(-110, 110) * p
        oy = rnd.uniform(-40, 150) * p
        a = 1 - 0.7 * p
        col = mix(K, THUMBS[i % len(THUMBS)], a)
        rrect(d, bx - 75 + ox, by - 55 + oy, bx + 75 + ox, by + 55 + oy, 16, fill=col)
    slide_line(d, lt, 2.2, 540, 1340, "\"saltar puede hacer que el contenido", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.3, 540, 1405, "parezca sin sentido\" · Katy Tam", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1490, "Univ. de Toronto · J. Exp. Psychol. General 2024", 30, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 280, "EL TRUCO:", 130, Y)
    slide_line(d, lt, 0.3, 540, 430, "UN VIDEO, ENTERO", 125, C)
    slide_line(d, lt, 0.55, 540, 545, "como en el cine: sin saltar ni adelantar", 42, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.7, 0.35))
    if e > 0.02:
        rrect(d, 540 - 330 * e, 640, 540 + 330 * e, 640 + 380 * e, 30, fill=K2, outline=C, width=6)
        thumb(d, 540, 640 + 170 * e, 520 * e, 240 * e, BLUE)
        bar_track(d, 540 - 280 * e, 640 + 330 * e, 560 * e, [Y], prog(lt, 0.9, 2.0), 0)
    pop_line(d, lt, 1.5, 540, 1180, "¿CUÁNTOS VIDEOS", 115, C)
    pop_line(d, lt, 1.75, 540, 1300, "SALTASTE HOY?", 125, Y)
    pill(d, lt, 2.2, 540, 1460, 520, "CONTAME ABAJO", fill=R, ink=C, size=44, h=100)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.05, "thump"); ev(0.3, "pop", 0.3); ev(0.6, "thump")
for k in range(8): ev(0.6 + k * 0.385, "swipe", 0.3)
ev(4.1, "tap"); ev(4.3, "thump"); ev(4.5, "click")
for k in range(10): ev(4.55 + k * 0.12, "pop", -0.4 + (k % 5) * 0.2)
ev(6.0, "pop"); ev(6.25, "tap"); ev(6.6, "click")
ev(8.05, "tap"); ev(8.3, "click"); ev(8.4, "pop", -0.3); ev(8.9, "pop", 0.3)
for k in range(10): ev(9.0 + k * 0.286, "click", 0.4)
ev(9.4, "tap"); ev(9.6, "click"); ev(10.2, "thump")
ev(12.05, "tap"); ev(12.6, "whoosh"); ev(12.8, "stamp")
for k in range(9): ev(13.3 + k * 0.1, "tick", -0.3 + k * 0.07)
ev(14.1, "pop"); ev(14.4, "swipe")
for k in range(5): ev(14.4 + k * 0.24, "tap", 0.3)
ev(16.05, "pop"); ev(16.3, "tap"); ev(16.5, "thump"); ev(16.8, "rustle"); ev(17.4, "rustle")
ev(18.2, "click"); ev(18.5, "tap")
ev(20.05, "pop"); ev(20.3, "tap"); ev(20.55, "click"); ev(20.7, "pop"); ev(20.9, "shimmer")
ev(21.5, "pop", -0.2); ev(21.75, "thump"); ev(22.2, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
