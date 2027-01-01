"""Short 2027-01-01 15:00 — Cómo te enganchan las apps.
¿Un botón te hizo sentir culpa? Confirmshaming (el "no" que te avergüenza): rastreo de ~11.000 tiendas online
(~53.000 páginas de producto): 1.818 patrones oscuros en 1.254 sitios (más de 1 de cada 10), entre ellos el
confirmshaming ("No gracias, no quiero aprovechar esta oferta increíble"). ¿Funciona? 1.963 personas en EE.UU.
a las que les ofrecían un "plan de protección de datos": aceptó 11,3% sin trucos, 25,8% con trucos leves y
41,9% con trucos agresivos.
Fuentes: Mathur et al., "Dark Patterns at Scale", Proc. ACM HCI 3 (CSCW), 2019 (Princeton; UChicago News 27/11/2019);
Luguri y Strahilevitz, "Shining a Light on Dark Patterns", Journal of Legal Analysis 13(1), 2021.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

CARD = (36, 36, 38)

def popup(d, cx, cy, e, press_no=0.0, hover=0.0, t=0.0):
    """Ventanita de oferta con SÍ enorme y 'no' chiquito y culposo."""
    if e <= 0.02: return
    w, h = 860 * e, 560 * e
    x0, y0 = cx - w / 2, cy - h / 2
    rrect(d, x0, y0, x0 + w, y0 + h, 44 * e, fill=CARD)
    if e < 0.9: return
    text_c(d, cx, y0 + 95, "¡20% OFF SOLO HOY!", "A", 80, Y, bg=CARD)
    text_c(d, cx, y0 + 170, "dejanos tu mail", "SemiBold", 40, C, bg=CARD)
    rrect(d, x0 + 60, y0 + 230, x0 + w - 60, y0 + 360, 34, fill=Y)
    text_c(d, cx, y0 + 295, "SÍ, QUIERO", "Black", 56, K, bg=Y)
    col = mix(G, R, hover)
    sx = math.sin(t * 40) * 6 * hover
    text_c(d, cx + sx, y0 + 450, "no, prefiero pagar de más", "SemiBold", 36, col, bg=CARD)
    d.line([S(cx - 215 + sx), S(y0 + 472), S(cx + 215 + sx), S(y0 + 472)], fill=col, width=S(2))

def finger(d, x, y, col=C):
    circle(d, x, y, 40, fill=col)
    rrect(d, x - 40, y, x + 40, y + 230, 30, fill=col)

def face(d, cx, cy, r, blush, sweat=0.0):
    circle(d, cx, cy, r, fill=C)
    for s in (-1, 1):
        circle(d, cx + s * r * 0.35, cy - r * 0.12, r * 0.09, fill=K)
        if blush > 0:
            d.ellipse([S(cx + s * r * 0.55 - r * 0.2), S(cy + r * 0.12), S(cx + s * r * 0.55 + r * 0.2), S(cy + r * 0.3)], fill=mix(C, R, blush * 0.8))
    # boca torcida
    d.arc([S(cx - r * 0.3), S(cy + r * 0.3), S(cx + r * 0.3), S(cy + r * 0.62)], 200, 340, fill=K, width=S(10))
    if sweat > 0:
        sx, sy = cx + r * 0.78, cy - r * 0.55 + sweat * 30
        d.polygon([(S(sx), S(sy - 40)), (S(sx - 22), S(sy + 8)), (S(sx + 22), S(sy + 8))], fill=(120, 190, 255))
        circle(d, sx, sy + 10, 23, fill=(120, 190, 255))

def store(d, cx, cy, s, col):
    d.polygon([(S(cx - s * 0.55), S(cy - s * 0.1)), (S(cx), S(cy - s * 0.5)), (S(cx + s * 0.55), S(cy - s * 0.1))], fill=col)
    rrect(d, cx - s * 0.42, cy - s * 0.1, cx + s * 0.42, cy + s * 0.45, 4, fill=col)
    rrect(d, cx - s * 0.12, cy + s * 0.12, cx + s * 0.12, cy + s * 0.45, 3, fill=K)

def b1(d, t):
    hov = clamp((t - 1.6) / 0.5) * (1 - clamp((t - 3.3) / 0.4))
    popup(d, 540, 520, back(prog(t, 0.0, 0.35)), hover=hov, t=t)
    if t > 1.0:
        fy = lerp(1100, 770, ease_out(prog(t, 1.0, 0.6)))
        fx = 540 + math.sin(t * 7) * 30 * hov
        finger(d, fx + 120, fy)
    pop_line(d, t, 0.1, 540, 1120, "¿UN BOTÓN TE HIZO", 130, C)
    pop_line(d, t, 0.4, 540, 1270, "SENTIR CULPA?", 160, Y)
    slide_line(d, t, 1.4, 540, 1420, "no es casualidad: está diseñado así", 46, C, kind="SemiBold", dy=25)

EXAMPLES = ["no, no me importa mi salud", "no, me gusta pagar de más", "no, prefiero seguir perdido"]

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 250, "SE LLAMA", 110, C)
    sx, sy = shake(lt, 0.55, 0.3, 14)
    pop_line(d, lt, 0.35, 540 + sx, 390 + sy, "CONFIRMSHAMING", 140, Y, dur=0.25)
    slide_line(d, lt, 0.8, 540, 500, "te avergüenzan para que digas que sí", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        face(d, 540, 820, 170 * e, clamp((lt - 1.4) / 1.2), sweat=clamp((lt - 2.0) / 1.0))
    for k, txt in enumerate(EXAMPLES):
        p = prog(lt, 1.3 + k * 0.5, 0.3)
        if p <= 0: continue
        y = 1110 + k * 125
        bw = 880 * ease_out(p)
        rrect(d, 540 - bw / 2, y - 48, 540 + bw / 2, y + 48, 48, fill=K2)
        if p > 0.6:
            text_c(d, 540, y, txt, "SemiBold", 42, mix(K2, R if k == 1 else C, clamp((p - 0.6) * 3)), bg=K2)
    slide_line(d, lt, 2.9, 540, 1520, "(ejemplos del estilo)", 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    n = int(11000 * ease_out(prog(lt, 0.2, 1.2)))
    pop_line(d, lt, 0.1, 540, 270, fmt_num(max(n, 0)), 190, Y)
    slide_line(d, lt, 0.3, 540, 420, "TIENDAS ONLINE REVISADAS", 90, C)
    reds = {3, 14, 17, 26, 38, 45}
    for i in range(50):
        r, c = divmod(i, 10)
        e = back(prog(lt, 0.3 + i * 0.02, 0.25))
        if e < 0.05: continue
        col = (90, 90, 90)
        if i in reds and lt > 1.9: col = mix((90, 90, 90), R, clamp((lt - 1.9) * 3))
        store(d, 135 + c * 90, 560 + r * 100, 70 * e, col)
    stamp(d, lt, 2.0, 540, 1170, 400, 95, "1.818 TRAMPAS", fill=R, ink=C, size=115)
    slide_line(d, lt, 2.4, 540, 1320, "en más de 1 de cada 10 sitios", 48, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1390, "y entre ellas, el \"no\" con culpa", 44, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.8, 540, 1470, "Mathur y otros, Princeton, 2019", 36, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 250, "¿FUNCIONA?", 150, Y)
    slide_line(d, lt, 0.35, 540, 370, "casi 2.000 personas, un plan que no pidieron", 40, C, kind="SemiBold", dy=20)
    bars = [(270, 0.113, "11%", "sin trucos", (110, 110, 110)), (540, 0.258, "26%", "trucos leves", Y), (810, 0.419, "42%", "trucos fuertes", R)]
    base = 1130
    for k, (x, v, lab, name, col) in enumerate(bars):
        p = ease_out(prog(lt, 0.5 + k * 0.4, 0.5))
        if p <= 0: continue
        hgt = 1300 * v * p
        rrect(d, x - 95, base - hgt, x + 95, base, 18, fill=col)
        text_c(d, x, base - hgt - 60, lab, "A", 90, C)
        text_c(d, x, base + 50, name, "SemiBold", 38, C)
    pop_line(d, lt, 2.1, 540, 1330, "CASI 4 VECES MÁS \"SÍ\"", 110, Y)
    slide_line(d, lt, 2.5, 540, 1450, "Luguri y Strahilevitz, J. of Legal Analysis 2021", 34, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "LA CULPA", 150, C)
    slide_line(d, lt, 0.3, 540, 410, "ES EL ANZUELO", 140, Y)
    # balanza que se inclina hacia el SÍ
    e = ease_out(prog(lt, 0.5, 0.3))
    if e > 0:
        ang = math.radians(14) * ease_in_out(prog(lt, 1.1, 0.7))
        px, py = 540, 700
        d.polygon([(S(px), S(py)), (S(px - 60), S(py + 380)), (S(px + 60), S(py + 380))], fill=K2)
        L = 330
        lx, ly = px - math.cos(ang) * L, py - math.sin(ang) * L
        rx, ry = px + math.cos(ang) * L, py + math.sin(ang) * L
        d.line([S(lx), S(ly), S(rx), S(ry)], fill=C, width=S(14))
        circle(d, px, py, 20, fill=C)
        # platos
        for (x, y) in ((lx, ly), (rx, ry)):
            d.line([S(x), S(y), S(x), S(y + 130)], fill=C, width=S(5))
            d.chord([S(x - 120), S(y + 90), S(x + 120), S(y + 190)], 0, 180, fill=C)
        # el SÍ pesa (cae en el plato derecho, que baja)
        rrect(d, rx - 105, ry + 10, rx + 105, ry + 135, 24, fill=Y)
        text_c(d, rx, ry + 72, "SÍ", "A", 90, K, bg=Y)
        rrect(d, lx - 40, ly + 100, lx + 40, ly + 138, 10, fill=(90, 90, 90))
        text_c(d, lx, ly + 119, "no", "SemiBold", 28, C, bg=(90, 90, 90))
    slide_line(d, lt, 1.6, 540, 1240, "el sí: grande y de color", 48, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.9, 540, 1310, "el no: chiquito, gris y con culpa", 48, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.4, 540, 1460, "TE EMPUJAN AL SÍ", 120, R)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 300, "EL TRUCO:", 130, C)
    slide_line(d, lt, 0.3, 540, 440, "TOCÁ EL NO SIN CULPA", 120, Y)
    e = back(prog(lt, 0.5, 0.3))
    if e > 0.02:
        press = prog(lt, 1.1, 0.25)
        col = mix(K2, GREEN, press)
        w = 620 * e
        rrect(d, 540 - w / 2, 560, 540 + w / 2, 680, 60, fill=col)
        if e > 0.9:
            text_c(d, 540, 620, "no, gracias", "Black", 52, C, bg=col)
        if press > 0:
            g = 40 * prog(lt, 1.1, 0.5)
            rrect(d, 540 - w / 2 - g, 560 - g, 540 + w / 2 + g, 680 + g, 60 + g, outline=mix(K, Y, 1 - prog(lt, 1.1, 0.5)), width=6)
    slide_line(d, lt, 1.2, 540, 770, "es un botón, no un juicio sobre vos", 46, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.8, 540, 1000, "¿CUÁL FUE EL PEOR", 120, C)
    pop_line(d, lt, 2.05, 540, 1140, "QUE VISTE?", 140, Y)
    slide_line(d, lt, 2.3, 540, 1270, "contalo en los comentarios", 44, C, kind="SemiBold", dy=20)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.05, "pop"); ev(0.15, "thump"); ev(0.45, "pop", 0.3); ev(1.0, "swipe", 0.4); ev(1.4, "tap")
for k in range(4): ev(1.7 + k * 0.35, "buzz", 0.3)
ev(4.1, "tap"); ev(4.5, "stamp"); ev(4.8, "tap"); ev(4.65, "pop")
ev(5.3, "pop", -0.3); ev(5.8, "pop", 0.0); ev(6.3, "pop", 0.3); ev(6.9, "tap")
ev(8.1, "pop")
for k in range(12): ev(8.2 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
for k in range(6): ev(8.4 + k * 0.17, "tap", -0.5 + k * 0.2)
ev(9.85, "stamp"); ev(10.4, "tap"); ev(10.6, "tap")
ev(12.1, "pop"); ev(12.35, "tap")
for k in range(3): ev(12.5 + k * 0.4, "rustle", -0.5 + k * 0.5); ev(12.9 + k * 0.4, "pop", -0.5 + k * 0.5)
ev(14.1, "thump"); ev(14.5, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.5, "whoosh"); ev(17.1, "thump"); ev(17.6, "tap"); ev(17.9, "tap"); ev(18.4, "stamp")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "pop"); ev(21.1, "click"); ev(21.15, "ding"); ev(21.2, "tap"); ev(21.8, "pop"); ev(22.05, "thump"); ev(22.3, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
