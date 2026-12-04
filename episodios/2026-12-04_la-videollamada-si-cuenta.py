"""Short 2026-12-04 20:00 — Chicos y pantallas: la videollamada con la abuela sí cuenta (y no es lo mismo que un video).
Fuentes: Myers, LeWitt, Gallo y Maselli, Lafayette College, "Baby FaceTime: can toddlers learn from online video chat?",
Developmental Science 2016 (ScienceDaily 18/07/2016; NPR 03/10/2016): 60 chicos de 1 a 2 años (12-25 meses), 2 grupos de 30,
1 semana: videollamada en vivo o video pregrabado (con pausas que "invitan" a responder) con la misma persona que les enseñaba
palabras, acciones y patrones con juguetes nuevos. Al final la conocieron en persona: solo los de la videollamada en vivo la
reconocieron y la prefirieron a una desconocida; respondían sincronizados con ella; desde ~17 meses empiezan a aprovecharla.
AAP (Academia Americana de Pediatría), "Tips for video chatting with infants and toddlers": la videollamada "no debería considerarse
tiempo de pantalla: es tiempo de vínculo"; los bebés miran la pantalla ~41% del tiempo de la llamada; consejos: misma hora cada semana,
sin tele de fondo, jugar a escondidas (cucú), cantar, mostrar juguetes.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC1 = "Myers et al., Lafayette College, Developmental Science 2016"
SRC2 = "Academia Americana de Pediatría (AAP)"

def screen_face(d, cx, cy, w, h, live=True, t=0.0, smile=1.0):
    """Celu acostado con una cara adentro + etiqueta EN VIVO (punto rojo que late) o GRABADO (triángulo de play)."""
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 40, fill=K2, outline=C, width=8)
    person(d, cx, cy + h * 0.12, h * 0.75, Y if live else (150, 150, 150))
    if live:
        a = 0.5 + 0.5 * math.sin(t * 7)
        rrect(d, cx - w / 2 + 25, cy - h / 2 + 25, cx - w / 2 + 225, cy - h / 2 + 85, 30, fill=K)
        circle(d, cx - w / 2 + 55, cy - h / 2 + 55, 14, fill=mix(K2, R, 0.4 + 0.6 * a))
        text_l(d, cx - w / 2 + 80, cy - h / 2 + 56, "EN VIVO", "Black", 32, C)
    else:
        rrect(d, cx - w / 2 + 25, cy - h / 2 + 25, cx - w / 2 + 225, cy - h / 2 + 85, 30, fill=K)
        px, py = cx - w / 2 + 52, cy - h / 2 + 55
        d.polygon([(S(px - 10), S(py - 14)), (S(px - 10), S(py + 14)), (S(px + 14), S(py))], fill=C)
        text_l(d, cx - w / 2 + 80, cy - h / 2 + 56, "GRABADO", "Black", 32, C)

def baby(d, cx, cy, s, col=C):
    """Bebé: cabeza grande con rulito + cuerpito."""
    circle(d, cx, cy - s * 0.2, s * 0.26, fill=col)
    d.arc([S(cx - s * 0.06), S(cy - s * 0.52), S(cx + s * 0.08), S(cy - s * 0.4)], 180, 20, fill=col, width=int(S(s * 0.03)))
    circle(d, cx - s * 0.09, cy - s * 0.22, s * 0.03, fill=K)
    circle(d, cx + s * 0.09, cy - s * 0.22, s * 0.03, fill=K)
    d.arc([S(cx - s * 0.08), S(cy - s * 0.16), S(cx + s * 0.08), S(cy - s * 0.06)], 20, 160, fill=K, width=int(S(s * 0.025)))
    rrect(d, cx - s * 0.22, cy + s * 0.08, cx + s * 0.22, cy + s * 0.45, s * 0.15, fill=col)

def bub(d, cx, cy, w, h, p, col, ink, txt, tail=-1):
    if p <= 0.02: return
    e = back(p)
    rrect(d, cx - w / 2 * e, cy - h / 2 * e, cx + w / 2 * e, cy + h / 2 * e, 30 * e, fill=col)
    tx = cx + tail * w * 0.3 * e
    d.polygon([(S(tx - 20 * e), S(cy + h / 2 * e - 2)), (S(tx + 20 * e), S(cy + h / 2 * e - 2)), (S(tx + tail * 30 * e), S(cy + h / 2 * e + 34 * e))], fill=col)
    if p > 0.5:
        text_c(d, cx, cy, txt, "Black", 40, ink, alpha=clamp((p - 0.5) * 3), bg=col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 240, "¿LA VIDEOLLAMADA", 112, C, dur=0.2)
    pop_line(d, t, 0.15, 540, 380, "CON LA ABUELA", 112, C, dur=0.2)
    pop_line(d, t, 0.3, 540, 530, "CUENTA COMO PANTALLA?", 98, Y, dur=0.22)
    e = back(prog(t, 0.5, 0.35))
    if e > 0.02:
        screen_face(d, 540, 900, 620 * e, 400 * e, live=True, t=t) if e > 0.6 else rrect(d, 540 - 310 * e, 900 - 200 * e, 540 + 310 * e, 900 + 200 * e, 40, fill=K2, outline=C, width=8)
    p = back(prog(t, 1.2, 0.35))
    if p > 0.02:
        baby(d, 540, 1300, 300 * p)
    slide_line(d, t, 2.5, 540, 1560, "spoiler: no es lo mismo que ponerle un video", 42, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 240, "60 CHICOS DE 1 Y 2 AÑOS", 100, C)
    slide_line(d, lt, 0.3, 540, 345, "1 semana · misma persona · juguetes nuevos", 40, C, kind="SemiBold", dy=25)
    for i, (live, lab) in enumerate(((True, "MITAD: EN VIVO"), (False, "MITAD: VIDEO GRABADO"))):
        y = 620 + i * 470
        p = prog(lt, 0.6 + i * 0.6, 0.3)
        if p <= 0: continue
        e = ease_out(p)
        x = 540 + (1 - e) * (-700 if i == 0 else 700)
        screen_face(d, x, y, 520, 320, live=live, t=lt)
        slide_line(d, lt, 0.8 + i * 0.6, 540, y + 205, lab, 64, Y if live else C, dy=20)
    slide_line(d, lt, 2.2, 540, 1500, "el grabado hacía pausas para que \"contesten\"", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.4, 540, 1570, SRC1, 28, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 240, "DESPUÉS LA CONOCIERON", 105, C)
    slide_line(d, lt, 0.3, 540, 360, "EN PERSONA", 125, Y)
    # dos adultos: la de la videollamada (amarilla) y una desconocida (gris)
    for i, (x, col, lab) in enumerate(((330, Y, "LA DEL VIDEO"), (750, (110, 110, 110), "DESCONOCIDA"))):
        p = back(prog(lt, 0.5 + i * 0.25, 0.35))
        if p > 0.02:
            person(d, x, 760, 380 * p, col)
        slide_line(d, lt, 0.7 + i * 0.25, x, 1010, lab, 50, col, kind="Black", dy=20)
    baby(d, 540, 1160, 200 * back(prog(lt, 1.0, 0.3))) if lt > 1.0 else None
    hp = prog(lt, 1.5, 0.35)
    if hp > 0:
        heart(d, 330, 520 - 40 * ease_out(hp), 120 * back(hp), R)
    pop_line(d, lt, 1.9, 540, 1380, "LA RECONOCIERON", 120, Y)
    slide_line(d, lt, 2.3, 540, 1490, "y la preferían... pero solo los de la llamada en vivo", 38, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1555, SRC1, 28, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 240, "LA CLAVE:", 130, C)
    slide_line(d, lt, 0.3, 540, 370, "QUE TE CONTESTE", 130, Y)
    # ida y vuelta de globitos entre la abuela (pantalla) y el bebé
    screen_face(d, 320, 740, 460, 320, live=True, t=lt) if lt > 0.4 else None
    baby(d, 790, 760, 260 * back(prog(lt, 0.5, 0.3))) if lt > 0.5 else None
    bub(d, 380, 1000, 420, 100, prog(lt, 0.9, 0.3), C, K, "¿DÓNDE ESTÁ?", tail=-1)
    bub(d, 760, 1150, 300, 100, prog(lt, 1.4, 0.3), Y, K, "¡ACÁ!", tail=1)
    bub(d, 380, 1300, 400, 100, prog(lt, 1.9, 0.3), C, K, "¡MUY BIEN!", tail=-1)
    slide_line(d, lt, 2.3, 540, 1450, "responder al toque, como en una charla de verdad", 38, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1515, "desde los ~17 meses ya le sacan provecho · " + SRC1.split(",")[0], 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 240, "LOS PEDIATRAS DICEN:", 105, C)
    sx, sy = shake(lt, 0.7, 0.3, 12)
    stamp(d, lt, 0.5, 540, 430, 440, 120, "NO ES PANTALLA,", fill=Y, ink=K, size=100)
    pop_line(d, lt, 1.0, 540 + sx, 640 + sy, "ES VÍNCULO", 150, Y)
    slide_line(d, lt, 1.2, 540, 750, "pero el bebé mira la pantalla solo ~41% de la llamada", 36, C, kind="SemiBold", dy=25)
    tips = ["JUGÁ AL CUCÚ", "CANTEN JUNTOS", "SIN TELE DE FONDO"]
    for i, tp in enumerate(tips):
        y = 920 + i * 170
        p = prog(lt, 1.6 + i * 0.3, 0.3)
        if p <= 0: continue
        e = ease_out(p)
        rrect(d, 140, y - 65, 140 + 800 * e, y + 65, 65, fill=K2)
        if p > 0.5:
            circle(d, 215, y, 35, fill=Y)
            text_c(d, 215, y, str(i + 1), "A", 50, K, bg=Y)
            text_l(d, 290, y, tp, "A", 72, C)
    slide_line(d, lt, 2.6, 540, 1460, SRC2 + ", consejos para videollamadas", 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 280, "UN VIDEO NO CONTESTA.", 90, C)
    slide_line(d, lt, 0.3, 540, 400, "LA ABUELA, SÍ.", 130, Y)
    p = back(prog(lt, 0.6, 0.3))
    if p > 0.02:
        heart(d, 540, 620, 200 * p, R)
    pop_line(d, lt, 1.4, 540, 880, "¿CON QUIÉN HACE", 120, C)
    pop_line(d, lt, 1.6, 540, 1020, "VIDEOLLAMADA EL TUYO?", 100, Y)
    pill(d, lt, 2.1, 540, 1190, 520, "CONTAME ABAJO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop", -0.2); ev(0.3, "pop", 0.2); ev(0.5, "ding"); ev(1.2, "pop"); ev(1.4, "shimmer"); ev(2.5, "tap")
ev(4.1, "tap"); ev(4.3, "tap", 0.3); ev(4.6, "swipe", -0.4); ev(5.0, "ding", -0.3); ev(5.2, "swipe", 0.4); ev(5.4, "click", 0.3)
ev(6.2, "tap"); ev(6.4, "tap")
ev(8.1, "tap"); ev(8.3, "tap"); ev(8.5, "pop", -0.3); ev(8.75, "pop", 0.3); ev(9.0, "pop"); ev(9.5, "shimmer", -0.3)
ev(9.9, "thump"); ev(10.3, "tap"); ev(10.5, "tap")
ev(12.1, "tap"); ev(12.3, "pop"); ev(12.4, "ding", -0.3); ev(12.5, "pop", 0.3)
ev(12.9, "pop", -0.3); ev(13.4, "pop", 0.3); ev(13.9, "pop", -0.3); ev(14.3, "tap"); ev(14.5, "tap")
ev(16.1, "tap"); ev(16.4, "stamp"); ev(16.6, "thump"); ev(17.0, "pop"); ev(17.2, "tap")
for i in range(3): ev(17.6 + i * 0.3, "swipe", 0.2); ev(17.75 + i * 0.3, "click", -0.3)
ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.6, "shimmer"); ev(21.4, "pop", -0.2); ev(21.6, "pop", 0.2); ev(22.1, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
