"""Short 2027-01-02 20:00 — Mente y emociones (enojo).
¿Descargás la bronca pegándole a algo? Bushman (2002): 600 universitarios (300 varones, 300 mujeres) a los que
les criticaron su ensayo a propósito; 3 grupos de 200: pegarle a una bolsa de boxeo pensando en quien los criticó
(con su foto), pegarle pensando en ponerse en forma, o quedarse quieto ~2 min. El grupo que pegó pensando en el
otro terminó con MÁS enojo y fue MÁS agresivo (ráfagas de ruido más fuertes al rival); quedarse quieto fue lo mejor.
Revisión 2024 (Kjærvik y Bushman, Ohio State): 154 estudios, 10.189 personas: descargarse no baja el enojo y
actividades que aceleran (correr) tampoco; lo que baja la activación sí ayuda (respiración lenta, relajación,
mindfulness, yoga suave, tomarse una pausa).
Fuentes: Bushman, "Does venting anger feed or extinguish the flame?", Personality and Social Psychology Bulletin
28(6), 724-731, 2002; Kjærvik y Bushman, Clinical Psychology Review, 2024 (Ohio State News 18/03/2024).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

BAG = (200, 40, 36)

def punch_bag(d, cx, top, s, swing=0.0):
    """Bolsa de boxeo colgada que se balancea (swing en radianes)."""
    L = s * 0.5
    ax, ay = cx + math.sin(swing) * L, top + math.cos(swing) * L
    d.line([S(cx), S(top), S(ax), S(ay)], fill=G, width=S(8))
    rrect(d, cx - 70, top - 24, cx + 70, top, 10, fill=G)
    w, h = s * 0.42, s * 0.95
    ca, sa = math.cos(-swing), math.sin(-swing)
    def P(x, y):
        return (S(ax + x * ca - y * sa), S(ay + x * sa + y * ca))
    pts = [P(-w / 2, 0), P(w / 2, 0), P(w / 2, h), P(-w / 2, h)]
    d.polygon(pts, fill=BAG)
    for yy in (0, h):
        c = P(0, yy)
        r = S(w / 2)
        d.ellipse([c[0] - r, c[1] - r * 0.35, c[0] + r, c[1] + r * 0.35], fill=BAG)
    for yy in (h * 0.18, h * 0.82):
        d.line([P(-w / 2, yy), P(w / 2, yy)], fill=(120, 20, 20), width=S(12))

def glove(d, x, y, s, col=R):
    circle(d, x, y, s * 0.5, fill=col)
    rrect(d, x - s * 0.9, y - s * 0.32, x - s * 0.2, y + s * 0.32, s * 0.15, fill=C)

def thermo(d, cx, top, bot, lvl):
    rrect(d, cx - 55, top, cx + 55, bot, 55, fill=K2, outline=C, width=8)
    circle(d, cx, bot + 40, 95, fill=mix(Y, R, lvl), outline=C, width=8)
    hh = (bot - top - 40) * lvl
    rrect(d, cx - 30, bot - hh, cx + 30, bot + 40, 30, fill=mix(Y, R, lvl))
    circle(d, cx, bot + 40, 78, fill=mix(Y, R, lvl))
    for k in range(5):
        yy = top + 60 + k * (bot - top - 80) / 4
        d.line([S(cx + 70), S(yy), S(cx + 110), S(yy)], fill=G, width=S(6))

def gauge(d, cx, cy, r, v):
    """Velocímetro: v 0..1 (verde→rojo)."""
    segs = 30
    for k in range(segs):
        a0 = 180 + k * 180 / segs
        col = mix(GREEN, Y, k / (segs / 2)) if k < segs / 2 else mix(Y, R, (k - segs / 2) / (segs / 2))
        d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], a0, a0 + 180 / segs - 1, fill=col, width=S(44))
    ang = math.radians(180 + 180 * v)
    d.line([S(cx), S(cy), S(cx + math.cos(ang) * r * 0.85), S(cy + math.sin(ang) * r * 0.85)], fill=C, width=S(16))
    circle(d, cx, cy, 30, fill=C)

def b1(d, t):
    hit = [0.9, 1.7, 2.5]
    sw = 0.0
    for h in hit:
        if t > h:
            dt = t - h
            sw += 0.35 * math.exp(-dt * 2.2) * math.sin(dt * 8)
    sx, sy = 0, 0
    for h in hit:
        a, b = shake(t, h, 0.25, 14)
        sx += a; sy += b
    e = ease_out(prog(t, 0.0, 0.3))
    punch_bag(d, 700 + sx, 70 - (1 - e) * 300, 460, sw)
    for h in hit:
        p = prog(t, h - 0.2, 0.2) * (1 - prog(t, h + 0.05, 0.25))
        if p > 0:
            glove(d, lerp(80, 520, p), 520, 150)
    pop_line(d, t, 0.0, 540 + sx, 940 + sy, "¿DESCARGÁS", 150, C, dur=0.25)
    pop_line(d, t, 0.2, 540 + sx, 1100 + sy, "LA BRONCA", 170, R)
    pop_line(d, t, 1.2, 540, 1270, "PEGÁNDOLE", 130, C)
    pop_line(d, t, 1.4, 540, 1410, "A ALGO?", 130, C)
    slide_line(d, t, 2.4, 540, 1570, "mirá lo que pasó en este experimento", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 270, "600 UNIVERSITARIOS", 110, C)
    slide_line(d, lt, 0.25, 540, 380, "les criticaron su trabajo a propósito", 44, C, kind="SemiBold", dy=20)
    pop_line(d, lt, 0.5, 540, 490, "Y DESPUÉS...", 100, Y)
    rows = [(0.9, "A", "le pegaron a una bolsa", "pensando en quien los criticó", R),
            (1.5, "B", "le pegaron a una bolsa", "pensando en hacer ejercicio", Y),
            (2.1, "C", "se quedaron quietos", "unos 2 minutos", C)]
    for k, (t0, L, l1, l2, col) in enumerate(rows):
        p = ease_out(prog(lt, t0, 0.35))
        if p <= 0: continue
        y = 700 + k * 270
        x = lerp(700, 0, p)
        rrect(d, 80 + x, y - 110, 1000 + x, y + 110, 40, fill=K2)
        circle(d, 190 + x, y, 70, fill=col)
        text_c(d, 190 + x, y - 4, L, "A", 90, K, bg=col)
        text_l(d, 300 + x, y - 32, l1, "Bold", 44, C)
        text_l(d, 300 + x, y + 32, l2, "SemiBold", 36, mix(K2, col, 0.9))
    slide_line(d, lt, 2.6, 540, 1560, "Bushman, Personality and Social Psychology Bulletin, 2002", 32, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 270, "¿QUIÉN TERMINÓ", 110, C)
    pop_line(d, lt, 0.25, 540, 400, "MÁS ENOJADO?", 140, R)
    lvl = ease_in_out(prog(lt, 0.6, 1.3))
    sx, sy = shake(lt, 1.9, 0.4, 12)
    thermo(d, 250 + sx, 560, 1080, 0.15 + 0.8 * lvl)
    pop_line(d, lt, 1.9, 680, 700, "EL A", 190, R)
    slide_line(d, lt, 2.1, 680, 830, "el que pegó", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.2, 680, 890, "pensando en el otro", 46, C, kind="SemiBold", dy=20)
    pill(d, lt, 2.5, 680, 1020, 560, "Y MÁS AGRESIVO", fill=R, ink=C, size=42, h=100)
    slide_line(d, lt, 2.7, 540, 1300, "el que menos se enojó: el que se quedó quieto", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1360, "Bushman, PSPB 2002 (200 por grupo)", 34, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 270, "EN 2024 REVISARON", 110, C)
    n = int(154 * ease_out(prog(lt, 0.4, 1.1)))
    if lt > 0.4:
        text_c(d, 540, 500, str(n), "A", 260, Y)
        slide_line(d, lt, 0.5, 540, 660, "ESTUDIOS", 90, C)
    nn = int(10189 * ease_out(prog(lt, 0.9, 1.0)))
    if lt > 0.9:
        text_c(d, 540, 790, fmt_num(nn) + " personas", "Bold", 56, C)
    stamp(d, lt, 2.0, 540, 1030, 380, 90, "DESCARGARSE", fill=R, ink=C, size=110)
    slide_line(d, lt, 2.3, 540, 1180, "NO BAJA EL ENOJO", 100, C)
    slide_line(d, lt, 2.6, 540, 1300, "y salir a correr enojado tampoco", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1370, "Kjærvik y Bushman, Clinical Psychology Review 2024", 32, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 270, "LO QUE SÍ FUNCIONA:", 110, C)
    pop_line(d, lt, 0.25, 540, 400, "BAJAR REVOLUCIONES", 108, GREEN)
    e = back(prog(lt, 0.3, 0.4))
    v = 0.92 - 0.8 * ease_in_out(prog(lt, 0.8, 1.6))
    if e > 0.02:
        gauge(d, 540, 820, 280 * e, v)
    items = [(1.2, "respirar lento"), (1.7, "tomarte una pausa"), (2.2, "relajar los músculos")]
    for k, (t0, txt) in enumerate(items):
        pill(d, lt, t0, 540, 960 + k * 130, 640, txt.upper(), fill=K2, ink=C, size=44, h=100)
    slide_line(d, lt, 2.6, 540, 1370, "también yoga suave o meditación", 42, C, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 330, "LA BRONCA", 150, R)
    slide_line(d, lt, 0.25, 540, 480, "NO SE DESCARGA:", 120, C)
    pop_line(d, lt, 0.5, 540, 640, "SE BAJA", 200, Y)
    slide_line(d, lt, 0.9, 540, 790, "respirá antes de reaccionar", 50, C, kind="SemiBold", dy=25)
    pill(d, lt, 1.4, 540, 1000, 800, "¿Y A VOS QUÉ TE CALMA?", fill=Y, ink=K, size=48, h=110)
    slide_line(d, lt, 1.7, 540, 1130, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "whoosh"); ev(0.05, "pop", -0.2); ev(0.2, "pop", 0.2)
for h in (0.9, 1.7, 2.5): ev(h, "thump", -0.3)
ev(1.2, "pop", 0.2); ev(1.4, "pop", -0.2); ev(2.4, "tap")
ev(4.05, "tap"); ev(4.25, "tap", 0.3); ev(4.5, "pop"); ev(4.9, "swipe", 0.4); ev(5.5, "swipe", 0.4); ev(6.1, "swipe", 0.4); ev(6.6, "tap")
ev(8.05, "tap"); ev(8.25, "pop")
for k in range(12): ev(8.6 + k * 0.11, "tick", -0.3)
ev(9.9, "stamp"); ev(10.1, "tap"); ev(10.5, "thump"); ev(10.7, "tap")
ev(12.05, "tap")
for k in range(16): ev(12.4 + k * 0.07, "tick", 0.3 if k % 2 else -0.3)
ev(12.5, "pop"); ev(13.0, "tap", 0.3); ev(13.85, "stamp"); ev(14.3, "pop"); ev(14.6, "tap")
ev(16.05, "tap"); ev(16.25, "pop")
for k in range(8): ev(16.8 + k * 0.2, "click", 0.2 if k % 2 else -0.2)
ev(17.2, "pop", -0.3); ev(17.7, "pop", 0.3); ev(18.2, "pop", -0.3); ev(18.6, "tap")
ev(20.05, "tap", -0.2); ev(20.25, "tap", 0.2); ev(20.5, "thump"); ev(20.9, "tap"); ev(21.4, "pop"); ev(21.7, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
