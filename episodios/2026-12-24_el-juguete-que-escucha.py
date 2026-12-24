"""Short 2026-12-24 20:00 — Chicos y pantallas: ¿el juguete que le regalás escucha? Juguetes conectados y privacidad.

Fuentes:
- Bundesnetzagentur (Agencia Federal de Redes de Alemania), comunicado 17/02/2017 "Bundesnetzagentur removes
  children's doll 'Cayla' from the market": la muñeca quedó prohibida en Alemania; los juguetes que pueden grabar
  sonido o imagen sin que se note amenazan la privacidad; si la conexión inalámbrica (p. ej. Bluetooth) no está
  bien protegida, cualquiera cerca puede escuchar; se espera que los padres la vuelvan inofensiva (no los persiguen).
  Jochen Homann: "es particularmente importante proteger la privacidad de los chicos".
- NPR 17/02/2017 "Banned In Germany: Kids' Doll Is Labeled An Espionage Device": conectada a internet, graba lo
  que oye y lo manda a servidores; ley alemana contra aparatos espía; multas de hasta 25.000 euros a quien la venda o tenga.
- CNNMoney 27/02/2017: juguetes de peluche CloudPets -> más de 820.000 cuentas y 2,2 millones de grabaciones de voz
  expuestas en una base de datos sin contraseña.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

F_DE = "Bundesnetzagentur (Alemania), 17/02/2017 · NPR"
F_OSO = "CNNMoney, 27/02/2017"
SKIN = (240, 200, 165)
PINK = (255, 120, 170)
BLUE = (90, 170, 255)
BROWN = (170, 110, 60)


def doll(d, cx, cy, s, t=0.0, mic=True):
    """Muñeca genérica inventada: cara redonda, dos rodetes, vestido. s ~ altura total."""
    u = s / 10
    # vestido
    d.polygon([(S(cx - u * 1.2), S(cy + u * 0.6)), (S(cx + u * 1.2), S(cy + u * 0.6)), (S(cx + u * 2.4), S(cy + u * 4.6)), (S(cx - u * 2.4), S(cy + u * 4.6))], fill=PINK)
    # brazos y piernas
    for sg in (-1, 1):
        rrect(d, cx + sg * u * 1.1 - u * 0.35, cy + u * 0.9, cx + sg * u * 1.1 + u * 0.35, cy + u * 3.2, u * 0.35, fill=SKIN)
        rrect(d, cx + sg * u * 0.8 - u * 0.4, cy + u * 4.4, cx + sg * u * 0.8 + u * 0.4, cy + u * 5.6, u * 0.3, fill=SKIN)
    # cabeza, rodetes y flequillo
    for sg in (-1, 1):
        circle(d, cx + sg * u * 1.9, cy - u * 3.2, u * 0.9, fill=BROWN)
    circle(d, cx, cy - u * 1.8, u * 2.2, fill=SKIN)
    d.pieslice([S(cx - u * 2.3), S(cy - u * 4.1), S(cx + u * 2.3), S(cy + u * 0.4)], 180, 360, fill=BROWN)
    blink = 1 if (t % 2.6) > 0.12 else 0.15
    for sg in (-1, 1):
        d.ellipse([S(cx + sg * u * 0.8 - u * 0.25), S(cy - u * 1.6 - u * 0.3 * blink), S(cx + sg * u * 0.8 + u * 0.25), S(cy - u * 1.6 + u * 0.3 * blink)], fill=K)
    d.arc([S(cx - u * 0.6), S(cy - u * 1.2), S(cx + u * 0.6), S(cy - u * 0.4)], 20, 160, fill=R, width=int(S(max(2, u * 0.18))))
    if mic:
        on = 0.5 + 0.5 * math.sin(t * 8)
        circle(d, cx, cy + u * 1.7, u * 0.38, fill=mix((120, 20, 20), R, on), outline=C, width=3)


def waves(d, cx, cy, r0, t, col=Y, n=3, side=0):
    for k in range(n):
        ph = (t * 0.9 + k / n) % 1.0
        r = r0 + ph * r0 * 1.6
        c = mix(K, col, 1 - ph)
        if side >= 0:
            d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], -40, 40, fill=c, width=S(10))
        if side <= 0:
            d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], 140, 220, fill=c, width=S(10))


def cloud(d, cx, cy, s, col=C):
    for dx, dy, r in [(-0.35, 0.05, 0.28), (0, -0.12, 0.36), (0.36, 0.04, 0.27)]:
        circle(d, cx + dx * s, cy + dy * s, r * s, fill=col)
    rrect(d, cx - s * 0.6, cy, cx + s * 0.6, cy + s * 0.3, s * 0.15, fill=col)


def bt(d, cx, cy, s, col=BLUE):
    """Ícono Bluetooth genérico (runa dibujada a mano)."""
    circle(d, cx, cy, s * 0.6, fill=col)
    pts = [(-0.22, -0.2), (0.2, 0.18), (0, 0.38), (0, -0.38), (0.2, -0.18), (-0.22, 0.2)]
    d.line([(S(cx + x * s), S(cy + y * s)) for x, y in pts], fill=C, width=int(S(max(3, s * 0.07))), joint="curve")


def bear(d, cx, cy, s, col=BROWN):
    u = s / 10
    for sg in (-1, 1):
        circle(d, cx + sg * u * 2.2, cy - u * 3.6, u * 1.0, fill=col)
        circle(d, cx + sg * u * 2.2, cy - u * 3.6, u * 0.5, fill=(210, 150, 100))
    circle(d, cx + 0, cy + u * 2.2, u * 3.0, fill=col)
    circle(d, cx, cy - u * 2.0, u * 2.7, fill=col)
    circle(d, cx, cy - u * 1.2, u * 1.1, fill=(220, 170, 120))
    circle(d, cx, cy - u * 1.6, u * 0.35, fill=K)
    for sg in (-1, 1):
        circle(d, cx + sg * u * 1.0, cy - u * 2.6, u * 0.28, fill=K)


def check(d, cx, cy, s, p, col=GREEN):
    circle(d, cx, cy, s, fill=col)
    if p > 0:
        a, b, c = (cx - s * 0.45, cy), (cx - s * 0.1, cy + s * 0.38), (cx + s * 0.5, cy - s * 0.35)
        if p < 0.5:
            q = p / 0.5
            d.line([S(a[0]), S(a[1]), S(lerp(a[0], b[0], q)), S(lerp(a[1], b[1], q))], fill=K, width=int(S(s * 0.2)))
        else:
            q = (p - 0.5) / 0.5
            d.line([S(a[0]), S(a[1]), S(b[0]), S(b[1]), S(lerp(b[0], c[0], q)), S(lerp(b[1], c[1], q))], fill=K, width=int(S(s * 0.2)), joint="curve")


def b1(d, t):
    pop_line(d, t, -0.25, 540, 360, "¿EL JUGUETE", 170, C)
    pop_line(d, t, 0.15, 540, 550, "QUE LE REGALÁS", 140, C)
    pop_line(d, t, 0.5, 540, 740, "TE ESCUCHA?", 180, Y)
    e = back(prog(t, 0.9, 0.4))
    if e > 0.02:
        doll(d, 540, 1170, 520 * e, t)
        if t > 1.5:
            waves(d, 540, 1170 + 52 * 1.7, 130, t, R)
    slide_line(d, t, 2.0, 540, 1720, "a una muñeca la prohibieron por eso", 46, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 280, "ALEMANIA, 2017:", 120, C)
    slide_line(d, lt, 0.3, 540, 425, "LA PROHIBIERON", 130, R)
    slide_line(d, lt, 0.5, 540, 545, "una muñeca con micrófono e internet", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        doll(d, 540, 840, 340 * e, lt)
        ban(d, 540, 900, 300 * e, ease_out(prog(lt, 1.2, 0.35)), width=30)
    pop_line(d, lt, 1.9, 540, 1310, "LA LLAMARON", 110, C)
    stamp(d, lt, 2.2, 540, 1460, 400, 95, "APARATO ESPÍA", fill=R, ink=C, size=120)
    slide_line(d, lt, 2.7, 540, 1600, F_DE, 32, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "GRABABA LO QUE OÍA", 115, C)
    slide_line(d, lt, 0.3, 540, 415, "Y LO MANDABA", 120, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        doll(d, 250, 900, 300 * e, lt)
        cloud(d, 850, 760, 260 * e, C)
        text_c(d, 850, 790, "INTERNET", "Black", int(38 * e) + 1, K, bg=C)
    # paquetes de audio viajando
    if lt > 0.8:
        for k in range(4):
            ph = ((lt - 0.8) * 0.8 + k / 4) % 1.0
            x = lerp(330, 640, ph); y = lerp(880, 790, ph) - math.sin(ph * math.pi) * 120
            rrect(d, x - 34, y - 22, x + 34, y + 22, 10, fill=Y)
            for j in range(4):
                hh = 6 + (j % 2) * 8
                d.rectangle([S(x - 20 + j * 12), S(y - hh), S(x - 14 + j * 12), S(y + hh)], fill=K)
    pop_line(d, lt, 2.0, 540, 1250, "MULTA DE HASTA", 100, C)
    pop_line(d, lt, 2.25, 540, 1380, "25.000 EUROS", 140, R)
    slide_line(d, lt, 2.55, 540, 1500, "a quien la vendiera o la tuviera (a los padres no los multaron)", 32, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.75, 540, 1570, F_DE, 32, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "Y CON BLUETOOTH", 120, C)
    slide_line(d, lt, 0.3, 540, 420, "MAL PROTEGIDO...", 120, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        doll(d, 300, 900, 300 * e, lt)
        bt(d, 300, 640, 90 * e)
    # extraño con celular que se conecta
    p = ease_out(prog(lt, 0.9, 0.5))
    if p > 0:
        x = lerp(1150, 790, p)
        person(d, x, 880, 330, (90, 90, 90))
        phone(d, x - 90, 960, 110, 190, buzz=0.0)
        circle(d, x - 90, 960, 30, fill=BLUE)
    if lt > 1.5:
        waves(d, 450, 880, 70, lt, R, side=1)
    pop_line(d, lt, 2.0, 540, 1260, "CUALQUIERA CERCA", 110, C)
    pop_line(d, lt, 2.25, 540, 1385, "PODÍA ESCUCHAR", 120, R)
    slide_line(d, lt, 2.6, 540, 1500, "advertencia de la agencia alemana · " + F_DE.split(" (")[0], 32, G, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 290, "OTRO CASO:", 110, C)
    slide_line(d, lt, 0.3, 540, 410, "OSITOS CONECTADOS", 115, Y)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        bear(d, 540, 760, 290 * e)
        # candado abierto
        lx, ly = 760, 650
        rrect(d, lx - 50 * e, ly, lx + 50 * e, ly + 80 * e, 12, fill=R)
        d.arc([S(lx - 35 * e), S(ly - 70 * e), S(lx + 35 * e), S(ly + 10 * e)], 180, 300, fill=R, width=S(12))
    v = 2_200_000 * ease_out(prog(lt, 0.9, 1.2))
    if lt > 0.85:
        sx, sy = shake(lt, 2.1, 0.3, 10)
        text_c(d, 540 + sx, 1130 + sy, fmt_num(v), "A", 170, R)
    pop_line(d, lt, 2.1, 540, 1280, "AUDIOS DE CHICOS Y PADRES", 82, C)
    slide_line(d, lt, 2.35, 540, 1390, "expuestos en internet, en una base sin contraseña", 40, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1465, "más de 820.000 cuentas · " + F_OSO, 32, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 280, "ANTES DE", 120, C)
    slide_line(d, lt, 0.3, 540, 410, "ENVOLVERLO:", 130, Y)
    items = ["¿tiene micrófono o cámara?", "¿se conecta a internet?", "cambiá la clave de fábrica"]
    for k, it in enumerate(items):
        e = ease_out(prog(lt, 0.5 + k * 0.3, 0.3))
        if e <= 0: continue
        y = 560 + k * 140
        rrect(d, 110 + (1 - e) * 80, y, 970, y + 110, 30, fill=K2)
        check(d, 180 + (1 - e) * 80, y + 55, 36, prog(lt, 0.7 + k * 0.3, 0.3))
        text_l(d, 245 + (1 - e) * 80, y + 55, it, "Bold", 44, C)
    pop_line(d, lt, 1.6, 540, 1140, "¿TU HIJO TIENE", 125, C)
    pop_line(d, lt, 1.8, 540, 1280, "UN JUGUETE ASÍ?", 125, Y)
    pill(d, lt, 2.2, 540, 1440, 520, "SÍ O NO", fill=R, ink=C, size=48, h=100)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.15, "pop", 0.3); ev(0.5, "thump")
ev(0.9, "pop"); ev(1.5, "shimmer"); ev(2.0, "tap")
ev(4.1, "tap", -0.2); ev(4.3, "thump"); ev(4.5, "tap")
ev(4.9, "pop"); ev(5.2, "swipe"); ev(5.3, "thump")
ev(5.9, "pop"); ev(6.0, "whoosh"); ev(6.2, "stamp"); ev(6.7, "click")
ev(8.1, "tap"); ev(8.3, "tap"); ev(8.4, "pop", -0.3); ev(8.5, "pop", 0.3)
for k in range(6): ev(8.9 + k * 0.3, "click", -0.4 + k * 0.16)
ev(10.0, "pop"); ev(10.25, "thump"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "tap"); ev(12.4, "pop"); ev(12.9, "swipe"); ev(13.4, "ding")
ev(13.5, "buzz"); ev(14.0, "pop"); ev(14.25, "thump"); ev(14.6, "tap")
ev(16.1, "tap"); ev(16.3, "pop"); ev(16.4, "pop", 0.2)
for k in range(12): ev(16.9 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(18.1, "thump"); ev(18.15, "stamp"); ev(18.35, "tap"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop")
for k in range(3): ev(20.5 + k * 0.3, "pop", -0.3 + k * 0.3); ev(20.75 + k * 0.3, "click")
ev(21.6, "pop", -0.2); ev(21.8, "pop", 0.2); ev(22.2, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
