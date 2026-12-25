"""Short 2026-12-25 15:00 — Curiosidades y hábitos: ¿regalo sorpresa o lo que te pidieron?

Fuentes:
- Francesca Gino y Francis Flynn, "Give them what they want: The benefits of explicitness in gift exchange",
  Journal of Experimental Social Psychology 47 (2011). Resumen: Stanford GSB, "Give Them the Gift They're Expecting"
  (15/09/2011); BPS Research Digest, "The psychology of gift giving".
  - Estudio 1 (casi 200 personas): recordaron regalos de casamiento; los de la lista se apreciaron más.
  - Estudio 2 (160): cumpleaños de la pareja; el que recibe valora más lo pedido y lo siente más pensado;
    el que regala cree que no hay diferencia.
  - Estudio 3 (90): lista de Amazon de 10 productos de 20 a 30 dólares; lo de la lista se vio más pensado y personal.
  - Estudio final (107 estudiantes): los que regalan creían que la plata sería lo menos valorado; los que reciben
    la valoraban más que lo que habían pedido.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Gino y Flynn, J. of Experimental Social Psychology, 2011"


def gift(d, cx, cy, s, box=R, ribbon=Y, lid_up=0.0):
    """Caja de regalo genérica dibujada con primitivas."""
    if s < 4: return
    rrect(d, cx - s * 0.45, cy - s * 0.15, cx + s * 0.45, cy + s * 0.5, s * 0.05, fill=box)
    d.rectangle([S(cx - s * 0.07), S(cy - s * 0.15), S(cx + s * 0.07), S(cy + s * 0.5)], fill=ribbon)
    ly = cy - s * 0.15 - lid_up * s * 0.35
    rrect(d, cx - s * 0.52, ly - s * 0.18, cx + s * 0.52, ly, s * 0.04, fill=mix(box, C, 0.15))
    d.rectangle([S(cx - s * 0.07), S(ly - s * 0.18), S(cx + s * 0.07), S(ly)], fill=ribbon)
    for side in (-1, 1):
        d.ellipse([S(cx + side * s * 0.03 - (s * 0.2 if side < 0 else 0)), S(ly - s * 0.34),
                   S(cx + side * s * 0.03 + (s * 0.2 if side > 0 else 0)), S(ly - s * 0.16)],
                  outline=ribbon, width=int(S(max(2, s * 0.05))))


def checklist(d, x0, y0, w, rows, done, t):
    """Lista de deseos con casilleros que se van tildando."""
    rrect(d, x0, y0, x0 + w, y0 + 110 * len(rows) + 40, 36, fill=K2)
    for i, txt in enumerate(rows):
        y = y0 + 75 + i * 110
        rrect(d, x0 + 40, y - 32, x0 + 104, y + 32, 12, outline=C, width=5)
        if i < done:
            d.line([S(x0 + 50), S(y), S(x0 + 68), S(y + 20), S(x0 + 98), S(y - 24)], fill=GREEN, width=S(10))
        text_l(d, x0 + 135, y, txt, "Bold", 44, C if i < done else G)


def envelope(d, cx, cy, s, col=GREEN):
    rrect(d, cx - s * 0.5, cy - s * 0.3, cx + s * 0.5, cy + s * 0.3, s * 0.05, fill=C)
    d.polygon([(S(cx - s * 0.5), S(cy - s * 0.3)), (S(cx + s * 0.5), S(cy - s * 0.3)), (S(cx), S(cy + s * 0.05))], fill=(215, 210, 200))
    circle(d, cx, cy + s * 0.08, s * 0.16, fill=col)
    text_c(d, cx, cy + s * 0.08, "$", "A", int(s * 0.24), K, bg=col)


def b1(d, t):
    e = back(prog(t, 0.05, 0.4))
    wob = math.sin(t * 9) * 6 * clamp(1 - abs(t - 1.6))
    gift(d, 540 + wob, 1420, 420 * e)
    if t > 1.5:
        q = back(prog(t, 1.5, 0.35))
        text_c(d, 540, 1060 - 60 * q, "?", "A", 220, Y, scale=q)
    pop_line(d, t, 0.0, 540, 360, "¿REGALO SORPRESA", 140, C)
    pop_line(d, t, 0.35, 540, 540, "O LO QUE", 140, C)
    pop_line(d, t, 0.65, 540, 720, "TE PIDIERON?", 160, Y)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "CASI 200 PERSONAS", 120, C)
    slide_line(d, lt, 0.35, 540, 410, "recordaron sus regalos de casamiento", 44, C, kind="SemiBold", dy=25)
    p = ease_out(prog(lt, 0.4, 0.3))
    if p > 0.02:
        checklist(d, 170, 520 + 40 * (1 - p), 740, ["Juego de vasos", "Licuadora", "Toallas", "Sartén"],
                  int(4 * prog(lt, 0.8, 1.2) + 0.001), lt)
    pop_line(d, lt, 2.1, 540, 1130, "LOS DE LA LISTA", 125, C)
    pop_line(d, lt, 2.35, 540, 1270, "GUSTARON MÁS", 140, GREEN)
    slide_line(d, lt, 2.6, 540, 1400, "que los que eligieron por su cuenta", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1490, FUENTE, 30, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 260, "PERO EL QUE REGALA", 110, C)
    slide_line(d, lt, 0.25, 540, 380, "CREE QUE DA LO MISMO", 110, R)
    # dos personas con globitos
    for k, (x, col, lab, t0) in enumerate([(300, Y, "SORPRESA", 0.6), (780, GREEN, "LO QUE PEDÍ", 1.3)]):
        e = back(prog(lt, t0, 0.35))
        if e > 0.02:
            person(d, x, 1000, 300 * e, C)
            bw = 200 * e
            rrect(d, x - bw, 620, x + bw, 760, 50, fill=col)
            d.polygon([(S(x - 20), S(758)), (S(x + 20), S(758)), (S(x), S(800))], fill=col)
            text_c(d, x, 690, lab, "A", 66, K, scale=e, bg=col)
            text_c(d, x, 1230, ["EL QUE REGALA", "EL QUE RECIBE"][k], "Black", 40, G, alpha=clamp(e))
    pop_line(d, lt, 2.1, 540, 1380, "Y EL QUE RECIBE LO", 100, C)
    pop_line(d, lt, 2.35, 540, 1500, "SIENTE MÁS PENSADO", 115, Y)
    slide_line(d, lt, 2.6, 540, 1610, "160 personas imaginaron el cumple de su pareja", 38, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 270, "LISTA DE 10 COSAS", 120, C)
    slide_line(d, lt, 0.3, 540, 390, "de 20 a 30 dólares, en una tienda online", 42, C, kind="SemiBold", dy=25)
    rnd = random.Random(3)
    cols = [R, Y, GREEN, (90, 170, 255), C]
    pick = 6
    for i in range(10):
        x = 170 + (i % 5) * 185
        y = 600 + (i // 5) * 230
        e = back(prog(lt, 0.4 + i * 0.07, 0.25))
        if e < 0.03: continue
        sel = lt > 1.6 and i == pick
        rrect(d, x - 80 * e, y - 95 * e, x + 80 * e, y + 95 * e, 22, fill=K2, outline=GREEN if sel else (60, 60, 60), width=8 if sel else 3)
        gift(d, x, y - 10, 110 * e * (1.15 if sel else 1), box=cols[i % 5], ribbon=K if cols[i % 5] in (Y, C) else Y)
    if lt > 1.6:
        pill(d, lt, 1.6, 540, 1110, 460, "ELEGIDO DE LA LISTA", fill=GREEN, ink=K, size=38, h=86)
    pop_line(d, lt, 2.2, 540, 1290, "MÁS PERSONAL", 140, Y)
    slide_line(d, lt, 2.45, 540, 1420, "que un regalo del mismo precio elegido a ciegas", 38, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1500, "90 personas · " + FUENTE, 28, G, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 280, "¿Y SI LE DAS PLATA?", 125, C)
    slide_line(d, lt, 0.3, 540, 400, "los que regalaban creían que era lo peor", 42, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        envelope(d, 540, 760, 420 * e)
    # monedas que caen
    for k in range(7):
        p = prog(lt, 0.9 + k * 0.12, 0.5)
        if 0 < p < 1:
            x = 300 + k * 80
            circle(d, x, lerp(520, 980, ease_out(p)), 28, fill=Y)
    stamp(d, lt, 1.8, 540, 1150, 370, 105, "LA PLATA GANÓ", fill=Y, ink=K, size=120)
    slide_line(d, lt, 2.2, 540, 1330, "la valoraron más que lo que habían pedido", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1410, "107 estudiantes · Gino y Flynn, 2011", 30, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 280, "EL CONSEJO:", 130, Y)
    slide_line(d, lt, 0.3, 540, 430, "SI TE PIDIÓ ALGO,", 110, C)
    slide_line(d, lt, 0.5, 540, 550, "REGALÁ ESO", 120, GREEN)
    slide_line(d, lt, 0.75, 540, 660, "no es falta de ideas: es escucharlo", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.9, 0.35))
    if e > 0.02:
        gift(d, 540, 900, 260 * e, box=GREEN, ribbon=Y)
    pop_line(d, lt, 1.5, 540, 1200, "¿Y VOS? ¿SORPRESA", 110, C)
    pop_line(d, lt, 1.75, 540, 1320, "O LO QUE PEDISTE?", 110, Y)
    pill(d, lt, 2.2, 540, 1480, 520, "CONTAME ABAJO", fill=R, ink=C, size=44, h=100)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.05, "thump"); ev(0.35, "pop", 0.3); ev(0.65, "thump")
ev(1.3, "rustle"); ev(1.45, "pop"); ev(1.6, "ding")
ev(4.1, "tap", -0.2); ev(4.35, "click"); ev(4.4, "swipe")
for k in range(4): ev(4.8 + k * 0.3, "tick", -0.2 + k * 0.13)
ev(6.1, "pop"); ev(6.35, "thump"); ev(6.6, "tap"); ev(6.8, "click")
ev(8.05, "tap"); ev(8.25, "thump"); ev(8.6, "pop", -0.4); ev(9.3, "pop", 0.4)
ev(10.1, "pop"); ev(10.35, "thump"); ev(10.6, "click")
ev(12.05, "tap"); ev(12.3, "click")
for k in range(10): ev(12.4 + k * 0.07, "pop", -0.4 + (k % 5) * 0.2)
ev(13.6, "ding"); ev(13.6, "toggle"); ev(14.2, "pop"); ev(14.45, "tap"); ev(14.6, "click")
ev(16.05, "tap"); ev(16.3, "click"); ev(16.5, "rustle"); ev(16.6, "pop")
for k in range(7): ev(16.9 + k * 0.12, "tick", -0.4 + k * 0.13)
ev(17.6, "whoosh"); ev(17.8, "stamp"); ev(18.2, "tap"); ev(18.4, "click")
ev(20.05, "pop"); ev(20.3, "tap"); ev(20.5, "thump"); ev(20.75, "click"); ev(20.9, "pop"); ev(20.95, "shimmer")
ev(21.5, "pop", -0.2); ev(21.75, "pop", 0.2); ev(22.2, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
