"""Short 2026-12-15 20:00 — Mente y emociones: ¿contar ovejas? mejor imaginá una escena (sueño)
Fuente: Harvey y Payne, "The management of unwanted pre-sleep thoughts in insomnia: distraction with imagery
versus general distraction", Behaviour Research and Therapy 40(3):267-277, 2002 (Univ. de Oxford; nota New Scientist 26/01/2002).
41 personas con insomnio, 3 grupos en la noche del experimento: imaginar una escena (distracción con imágenes),
distracción general (la prensa lo contó como "contar ovejas") o sin instrucciones. Imaginar: se durmieron antes
y con menos pensamientos molestos que sin instrucciones; la distracción general no mostró ese beneficio.
Sin cifra de minutos en pantalla (la nota de prensa da ~20 min pero con otro N): no se usa.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

WATER = (90, 170, 255)
PURPLE = (60, 50, 110)

def sheep(d, cx, cy, s, col=C, head=(60, 60, 60), legs_phase=0.0):
    for k in (-1, 1):
        lx = cx + k * s * 0.22
        sw = math.sin(legs_phase + k) * s * 0.06
        rrect(d, lx - s * 0.05 + sw, cy + s * 0.1, lx + s * 0.05 + sw, cy + s * 0.42, s * 0.03, fill=head)
    for dx, dy, r in [(-0.25, 0, 0.2), (0, -0.08, 0.24), (0.25, 0, 0.2), (-0.12, 0.1, 0.2), (0.14, 0.1, 0.2)]:
        circle(d, cx + dx * s, cy + dy * s, r * s, fill=col)
    d.ellipse([S(cx + s * 0.32), S(cy - s * 0.2), S(cx + s * 0.58), S(cy + s * 0.1)], fill=head)
    circle(d, cx + s * 0.5, cy - s * 0.1, s * 0.03, fill=C)

def fence(d, cx, cy, w, h):
    col = (150, 110, 70)
    for k in (-1, 0, 1):
        rrect(d, cx + k * w * 0.4 - 14, cy - h, cx + k * w * 0.4 + 14, cy, 6, fill=col)
    for yy in (0.35, 0.7):
        rrect(d, cx - w / 2, cy - h * yy - 12, cx + w / 2, cy - h * yy + 12, 6, fill=col)

def head_profile(d, cx, cy, s, col=K2, outline=C):
    """Cabeza de perfil (mirando a la derecha)."""
    circle(d, cx, cy, s * 0.5, fill=col, outline=outline, width=8)
    d.polygon([(S(cx + s * 0.42), S(cy - s * 0.05)), (S(cx + s * 0.6), S(cy + s * 0.12)), (S(cx + s * 0.4), S(cy + s * 0.2))], fill=col)
    rrect(d, cx - s * 0.18, cy + s * 0.4, cx + s * 0.18, cy + s * 0.75, 10, fill=col, outline=outline, width=8)
    circle(d, cx, cy, s * 0.5 - 8, fill=col)

def waterfall_scene(d, cx, cy, w, h, t, a=1.0):
    """Mini paisaje: montañas, cascada, laguna."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    rrect(d, x0, y0, x1, y1, 40, fill=(20, 40, 70))
    d.polygon([(S(x0 + 20), S(y1 - h * 0.3)), (S(cx - w * 0.15), S(y0 + h * 0.15)), (S(cx + w * 0.05), S(y1 - h * 0.3))], fill=(40, 110, 80))
    d.polygon([(S(cx - w * 0.05), S(y1 - h * 0.3)), (S(cx + w * 0.22), S(y0 + h * 0.1)), (S(x1 - 20), S(y1 - h * 0.3))], fill=(30, 90, 65))
    # cascada
    fx0, fx1 = cx + w * 0.08, cx + w * 0.2
    d.rectangle([S(fx0), S(y0 + h * 0.25), S(fx1), S(y1 - h * 0.25)], fill=WATER)
    for k in range(5):
        yy = y0 + h * 0.25 + ((t * 160 + k * 50) % (h * 0.5))
        d.line([S(fx0 + 10 + k * 8), S(yy), S(fx0 + 10 + k * 8), S(min(yy + 30, y1 - h * 0.25))], fill=C, width=S(4))
    # laguna
    d.ellipse([S(x0 + 30), S(y1 - h * 0.32), S(x1 - 30), S(y1 - 20)], fill=(40, 120, 200))
    sun(d, x0 + w * 0.18, y0 + h * 0.2, h * 0.07, t, col=Y)

def b1(d, t):
    stars(d, t)
    moon(d, 860, 230, 80)
    fence(d, 540, 720, 300, 170)
    # ovejas saltando la cerca en loop
    for k in range(3):
        ph = (t * 0.55 + k / 3) % 1.0
        x = lerp(-150, 1230, ph)
        y = 640 - math.sin(clamp((x - 300) / 480) * math.pi) * 230
        sheep(d, x, y, 170, legs_phase=t * 12 + k)
    pop_line(d, t, 0.1, 540, 930, "¿CONTÁS", 160, C)
    pop_line(d, t, 0.35, 540, 1120, "OVEJAS", 200, Y)
    pop_line(d, t, 0.6, 540, 1295, "PARA DORMIR?", 140, C)
    slide_line(d, t, 1.4, 540, 1430, "un estudio probó algo que funcionó mejor", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 280, "41 PERSONAS", 160, Y)
    slide_line(d, lt, 0.25, 540, 420, "CON INSOMNIO", 120, C)
    # grilla de 41 personitas que van apareciendo
    n = 41
    for i in range(n):
        p = ease_out(prog(lt, 0.4 + i * 0.03, 0.25))
        if p <= 0: continue
        row, col = divmod(i, 7)
        x = 540 + (col - 3) * 120
        y = 600 + row * 130
        person(d, x, y + (1 - p) * 30, 100, mix(K, C, p))
    slide_line(d, lt, 2.0, 540, 1430, "Universidad de Oxford, una noche de prueba", 44, C, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 280, "3 GRUPOS", 160, C)
    cards = [("IMAGINAR", "una escena tranquila", Y, 0.4),
             ("DISTRAERSE", "con cualquier cosa (tipo ovejas)", C, 0.8),
             ("NADA", "sin instrucciones", G, 1.2)]
    for i, (big, small, col, t0) in enumerate(cards):
        p = ease_out(prog(lt, t0, 0.35))
        if p <= 0: continue
        y = 480 + i * 270
        x = lerp(1400, 540, p)
        rrect(d, x - 450, y, x + 450, y + 220, 40, fill=K2, outline=col, width=6)
        circle(d, x - 340, y + 110, 62, fill=col)
        text_c(d, x - 340, y + 106, str(i + 1), "A", 80, K, bg=col)
        text_l(d, x - 240, y + 80, big, "A", 84, col)
        text_l(d, x - 240, y + 160, small, "SemiBold", 36, C)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 270, "GANÓ IMAGINAR", 140, Y)
    e = back(prog(lt, 0.3, 0.45))
    if e > 0.02:
        waterfall_scene(d, 540, 680, 800 * e, 480 * e, lt)
    slide_line(d, lt, 0.9, 540, 1000, "una cascada, unas vacaciones… con detalles", 44, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 1.5, 540, 1150, "SE DURMIERON", 120, C)
    pop_line(d, lt, 1.7, 540, 1280, "MÁS RÁPIDO", 140, Y)
    slide_line(d, lt, 2.2, 540, 1400, "y con menos pensamientos que molestan", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.4, 540, 1500, "Harvey y Payne, Behaviour Research and Therapy 2002", 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 270, "¿POR QUÉ?", 160, C)
    head_profile(d, 540, 760, 520)
    # preocupaciones que se van empujadas por la escena
    worries = ["¿Y MAÑANA?", "¿LA PLATA?", "¿EL EXAMEN?"]
    push = ease_in_out(prog(lt, 1.0, 1.2))
    for i, w in enumerate(worries):
        p = ease_out(prog(lt, 0.25 + i * 0.2, 0.3))
        if p <= 0: continue
        ang = -2.3 + i * 1.0
        r0 = 120 + push * 420
        x = 540 + math.cos(ang) * r0
        y = 740 + math.sin(ang) * r0 * 0.6
        if push < 0.95:
            pill(d, 99, 0, x, y, 280, w, fill=mix(R, K, push), ink=C, size=34, h=70)
    if push > 0.3:
        waterfall_scene(d, 540, 740, 400 * push, 260 * push, lt)
    slide_line(d, lt, 2.0, 540, 1220, "una escena con detalles ocupa la cabeza", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.2, 540, 1290, "y no deja lugar a las preocupaciones", 46, Y, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    stars(d, lt)
    moon(d, 540, 320, 90)
    slide_line(d, lt, 0.05, 540, 520, "ESTA NOCHE PROBÁ:", 120, C)
    slide_line(d, lt, 0.3, 540, 650, "IMAGINÁ UN LUGAR", 130, Y)
    slide_line(d, lt, 0.7, 540, 780, "sonidos, colores, la temperatura del aire", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 0.9, 540, 845, "si el insomnio dura semanas, consultá a un médico", 40, G, kind="SemiBold", dy=20)
    pill(d, lt, 1.4, 540, 1010, 760, "¿QUÉ LUGAR IMAGINARÍAS VOS?", fill=Y, ink=K, size=42, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "shimmer"); ev(0.1, "pop", -0.3); ev(0.35, "thump"); ev(0.6, "pop", 0.3); ev(1.4, "tap")
for k in range(7): ev(0.9 + k * 0.6, "tap", -0.5 + (k % 3) * 0.5)
ev(4.05, "thump"); ev(4.25, "tap")
for i in range(0, 41, 3): ev(4.4 + i * 0.03, "tick", -0.4 + (i % 7) * 0.13)
ev(6.0, "tap")
ev(8.05, "pop"); ev(8.4, "swipe", 0.5); ev(8.5, "tap"); ev(8.8, "swipe", 0.5); ev(8.9, "tap"); ev(9.2, "swipe", 0.5); ev(9.3, "tap")
ev(12.05, "pop"); ev(12.3, "shimmer"); ev(12.5, "rustle"); ev(12.9, "tap"); ev(13.5, "pop"); ev(13.7, "thump"); ev(14.2, "tap"); ev(14.4, "tap")
ev(16.05, "pop"); ev(16.25, "pop", -0.4); ev(16.45, "pop", 0.4); ev(16.65, "pop", 0.0); ev(17.0, "whoosh"); ev(17.6, "shimmer"); ev(18.0, "tap"); ev(18.2, "tap")
ev(20.05, "tap"); ev(20.3, "pop"); ev(20.7, "tap"); ev(20.9, "tap"); ev(21.4, "click"); ev(21.5, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
