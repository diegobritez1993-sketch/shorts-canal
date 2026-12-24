"""Short 2026-12-24 15:00 — Cómo te enganchan las apps: ¿ese aviso te lo eligió una IA? Los recordatorios de Duolingo.

Fuentes:
- Kevin Yancey y Burr Settles, "Hi, it's Duo: the AI behind the meme", Duolingo Blog, 03/09/2020:
  "millones de recordatorios por día"; analizaron ~200 millones de recordatorios en 34 días; un algoritmo
  "bandido" (forma de IA que elige una y otra vez entre las mismas opciones) aprende qué aviso hace que completes
  una lección; los avisos nuevos convencen más pero la novedad se gasta, así que baja los que ya viste hace poco;
  el mismo aviso funciona distinto según el idioma.
- Yancey y Settles, "A Sleeping, Recovering Bandit Algorithm for Optimizing Recurring Notifications", KDD 2020
  (research.duolingo.com): prueba A/B -> +0,5% usuarios activos diarios, +2% retención de usuarios nuevos (D1 +2,2%, D7 +2,0%).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Duolingo Blog, 2020 · Yancey y Settles, KDD 2020"
BLUE = (90, 170, 255)
MSGS = ["¡Es hora de practicar!", "Hoy no practicaste...", "5 minutos y listo", "¿Te olvidaste de mí?"]


def notif(d, cx, cy, w, txt, col=Y, alpha=1.0, scale=1.0):
    """Tarjeta de notificación genérica (ícono propio: campanita)."""
    if scale < 0.03: return
    w2, h2 = w * scale / 2, 70 * scale
    bg = mix(K, K2, alpha)
    rrect(d, cx - w2, cy - h2, cx + w2, cy + h2, 30 * scale, fill=bg, outline=mix(K, (70, 70, 70), alpha), width=3)
    rrect(d, cx - w2 + 22 * scale, cy - 44 * scale, cx - w2 + 110 * scale, cy + 44 * scale, 22 * scale, fill=mix(K, col, alpha))
    bell(d, cx - w2 + 66 * scale, cy, 60 * scale, mix(col, K, 0.75 if alpha > 0.5 else 0.9))
    text_l(d, cx - w2 + 135 * scale, cy - 22 * scale, "APP DE IDIOMAS · ahora", "Bold", 26 * scale, mix(K, G, alpha))
    text_l(d, cx - w2 + 135 * scale, cy + 20 * scale, txt, "SemiBold", 33 * scale, mix(K, C, alpha))


def slot(d, cx, cy, s, t, spin_end, pick):
    """Tragamonedas genérica con 3 rodillos de mensajes (dibujo propio)."""
    rrect(d, cx - s * 0.55, cy - s * 0.42, cx + s * 0.55, cy + s * 0.48, s * 0.08, fill=(150, 30, 30), outline=C, width=8)
    rrect(d, cx - s * 0.45, cy - s * 0.62, cx + s * 0.45, cy - s * 0.42, s * 0.06, fill=Y)
    text_c(d, cx, cy - s * 0.52, "¿CUÁL FUNCIONA?", "A", int(s * 0.11), K, bg=Y)
    # palanca
    d.line([S(cx + s * 0.55), S(cy), S(cx + s * 0.7), S(cy - s * 0.05)], fill=C, width=S(14))
    pull = 1 - prog(t, 0.3, 0.4)
    ky = lerp(cy + s * 0.15, cy - s * 0.35, pull)
    d.line([S(cx + s * 0.7), S(cy - s * 0.05), S(cx + s * 0.7), S(ky)], fill=C, width=S(12))
    circle(d, cx + s * 0.7, ky, s * 0.06, fill=R)
    icons = [(Y, "A"), (BLUE, "B"), (GREEN, "C"), (R, "D")]
    for k in range(3):
        x = cx + (k - 1) * s * 0.32
        rrect(d, x - s * 0.14, cy - s * 0.3, x + s * 0.14, cy + s * 0.3, s * 0.04, fill=C)
        stop = spin_end + k * 0.25
        if t < stop:
            idx = int(t * 14 + k * 3) % 4
            off = ((t * 14 + k * 3) % 1) * s * 0.3 - s * 0.15
        else:
            idx, off = pick, 0
        col, lab = icons[idx]
        rrect(d, x - s * 0.1, cy + off - s * 0.12, x + s * 0.1, cy + off + s * 0.12, s * 0.03, fill=col)
        text_c(d, x, cy + off, lab, "A", int(s * 0.14), K, bg=col)
    rrect(d, cx - s * 0.48, cy + s * 0.36, cx + s * 0.48, cy + s * 0.42, 6, fill=(90, 15, 15))


def b1(d, t):
    # celular con avisos que caen
    phone(d, 540, 1300, 580, 760, buzz=clamp(1 - abs(t - 1.4) * 2), t=t)
    for k, m in enumerate(MSGS[:3]):
        e = back(prog(t, 0.9 + k * 0.45, 0.35))
        notif(d, 540, 1080 + k * 165, 530, m, alpha=1.0, scale=e * 0.92)
    pop_line(d, t, -0.25, 540, 380, "¿ESE AVISO", 170, C)
    pop_line(d, t, 0.15, 540, 570, "TE LO ELIGIÓ", 150, C)
    pop_line(d, t, 0.5, 540, 760, "UNA IA?", 200, Y)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 285, "MILLONES DE AVISOS", 115, C)
    slide_line(d, lt, 0.3, 540, 440, "POR DÍA", 140, Y)
    slide_line(d, lt, 0.5, 540, 560, "en una app de idiomas: Duolingo", 44, C, kind="SemiBold", dy=25)
    # lluvia de campanitas
    n = int(35 * ease_out(prog(lt, 0.6, 1.6)))
    rnd = random.Random(5)
    for i in range(35):
        x = 150 + (i % 7) * 130
        y = 680 + (i // 7) * 110
        if i < n:
            sc = back(prog(lt, 0.6 + i * 0.045, 0.25))
            bell(d, x + rnd.uniform(-10, 10), y, 80 * sc, Y if i % 5 else R)
    pop_line(d, lt, 2.3, 540, 1330, "Y MIRAN CUÁL", 110, C)
    pop_line(d, lt, 2.5, 540, 1450, "TE HACE VOLVER", 110, Y)
    slide_line(d, lt, 2.8, 540, 1560, FUENTE, 32, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 300, "ESTUDIARON", 120, C)
    v = 200_000_000 * ease_out(prog(lt, 0.4, 1.6))
    if lt > 0.35:
        sx, sy = shake(lt, 2.05, 0.3, 10)
        text_c(d, 540 + sx, 520 + sy, fmt_num(v), "A", 150, Y)
    slide_line(d, lt, 0.5, 540, 660, "de recordatorios", 54, C, kind="SemiBold", dy=25)
    # barra de 34 días
    days = int(34 * ease_out(prog(lt, 0.5, 1.6)))
    x0, cw = 75, 27.4
    for i in range(34):
        x = x0 + i * cw
        col = Y if i < days else (50, 50, 50)
        rrect(d, x, 800, x + cw - 6, 900, 6, fill=col)
    pop_line(d, lt, 2.1, 540, 1040, "EN 34 DÍAS", 150, C)
    slide_line(d, lt, 2.4, 540, 1170, "para aprender qué mensaje te convence", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1250, FUENTE, 32, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "FUNCIONA COMO", 115, C)
    slide_line(d, lt, 0.3, 540, 400, "UNA TRAGAMONEDAS", 115, Y)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        slot(d, 520, 870, 560 * e, lt, 1.0, 2)
    pop_line(d, lt, 2.2, 540, 1250, "PRUEBA MENSAJES", 110, C)
    pop_line(d, lt, 2.45, 540, 1370, "Y SE QUEDA CON EL QUE GANA", 78, GREEN)
    slide_line(d, lt, 2.7, 540, 1475, "algoritmo \"bandido\": así se llama de verdad", 40, C, kind="SemiBold", dy=25)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "LO NUEVO ENGANCHA", 110, C)
    slide_line(d, lt, 0.3, 540, 415, "PERO SE GASTA", 120, R)
    slide_line(d, lt, 0.5, 540, 530, "por eso te los va rotando", 46, C, kind="SemiBold", dy=25)
    # carrusel de avisos que rota
    for k in range(3):
        ph = (lt * 0.9 + k / 3) % 1.0
        y = lerp(980, 620, ph)
        a = clamp(math.sin(ph * math.pi) * 1.6)
        if lt > 0.5:
            notif(d, 540, y, 760, MSGS[(k + int(lt * 0.9)) % 4], col=[Y, BLUE, GREEN][k], alpha=a, scale=1.0)
    stamp(d, lt, 1.9, 540, 1180, 220, 110, "+2%", fill=GREEN, ink=K, size=150)
    slide_line(d, lt, 2.3, 540, 1350, "más usuarios nuevos que vuelven", 50, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.5, 540, 1425, "prueba A/B · Yancey y Settles, KDD 2020", 32, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 285, "EL TRUCO:", 130, Y)
    slide_line(d, lt, 0.3, 540, 445, "ELEGÍ VOS LA HORA", 120, C)
    q = 1 - ease_in_out(prog(lt, 0.8, 0.35))
    toggle_row(d, 110, 570, "Avisos de la app", q)
    e = back(prog(lt, 1.2, 0.35))
    if e > 0.02:
        clock(d, 540, 950, 150 * e, prog(lt, 1.2, 0.8), turns=1, fill_deg=90)
    slide_line(d, lt, 1.4, 540, 1170, "una alarma tuya, para estudiar cuando vos querés", 38, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.8, 540, 1340, "¿A VOS TE ESCRIBE", 110, C)
    pop_line(d, lt, 2.0, 540, 1460, "TODOS LOS DÍAS?", 110, Y)
    pill(d, lt, 2.4, 540, 1610, 520, "SÍ O NO", fill=R, ink=C, size=46, h=100)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.3); ev(0.15, "pop", 0.3); ev(0.5, "thump")
ev(0.9, "pop"); ev(1.2, "buzz"); ev(1.35, "pop", 0.2); ev(1.8, "pop", -0.2)
ev(4.1, "tap", -0.2); ev(4.3, "tap", 0.2); ev(4.5, "click")
for k in range(12): ev(4.6 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(6.3, "pop"); ev(6.5, "thump"); ev(6.8, "click")
ev(8.1, "tap")
for k in range(14): ev(8.4 + k * 0.11, "tick", 0.2)
ev(10.05, "thump"); ev(10.1, "pop"); ev(10.4, "tap"); ev(10.6, "click")
ev(12.1, "tap"); ev(12.3, "tap"); ev(12.4, "pop"); ev(12.4, "click")
for k in range(6): ev(12.5 + k * 0.1, "tick", -0.3 + k * 0.12)
ev(13.0, "click", -0.3); ev(13.25, "click"); ev(13.5, "click", 0.3); ev(13.6, "ding")
ev(14.2, "pop"); ev(14.45, "thump"); ev(14.7, "tap")
ev(16.1, "tap"); ev(16.3, "thump"); ev(16.5, "swipe")
ev(17.0, "swipe"); ev(17.75, "whoosh"); ev(17.9, "stamp"); ev(18.3, "tap"); ev(18.5, "tap")
ev(20.1, "pop"); ev(20.3, "tap"); ev(20.8, "toggle"); ev(21.2, "pop")
for k in range(6): ev(21.3 + k * 0.12, "tick", 0.2)
ev(21.8, "pop", -0.2); ev(22.0, "pop", 0.2); ev(22.4, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
