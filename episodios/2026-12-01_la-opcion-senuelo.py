"""Short 2026-12-01 15:00 — Curiosidades y hábitos (dinero): el efecto señuelo.
Fuente: Dan Ariely, "Predictably Irrational" (2008), experimento con la suscripción de The Economist,
contado en The Conversation / QUT, "The decoy effect: how you are influenced to choose without really knowing it" (2019).
- 100 estudiantes. Con 2 opciones (solo web vs. solo papel al doble de precio): 68% eligió solo web.
- Agregando papel + web al MISMO precio que solo papel (señuelo = solo papel): solo 16% eligió web, 84% el combo.
- Ejemplo de jugos (misma nota): chico 350 ml $6,10 / mediano 450 ml $7,10 / grande 610 ml $7,50 → el mediano empuja al grande.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

def card(d, cx, cy, w, h, title, sub, price, e, col=C, hl=False, decoy=0.0):
    if e <= 0.02: return
    ww, hh = w * e, h * e
    rrect(d, cx - ww / 2, cy - hh / 2, cx + ww / 2, cy + hh / 2, 30 * e, fill=K2,
          outline=(Y if hl else (R if decoy > 0.5 else (80, 80, 80))), width=6)
    if e < 0.85: return
    text_c(d, cx, cy - h * 0.28, title, "Black", 40 if len(title) < 9 else 34, col, bg=K2)
    text_c(d, cx, cy - h * 0.10, sub, "SemiBold", 30, G, bg=K2)
    text_c(d, cx, cy + h * 0.20, price, "A", 90, Y if not decoy else R, bg=K2)

def tag(d, cx, cy, s, txt, col, rot=0.0):
    """Etiqueta de precio con agujerito."""
    w, h = s, s * 0.55
    pts = [(-w / 2, -h / 2), (w / 2 - h / 2, -h / 2), (w / 2, 0), (w / 2 - h / 2, h / 2), (-w / 2, h / 2)]
    ca, sa = math.cos(rot), math.sin(rot)
    P = [(S(cx + x * ca - y * sa), S(cy + x * sa + y * ca)) for x, y in pts]
    d.polygon(P, fill=col)
    hx, hy = w / 2 - h / 2 + 4, 0
    circle(d, cx + hx * ca - hy * sa, cy + hx * sa + hy * ca, s * 0.05, fill=K)
    text_c(d, cx - s * 0.08, cy, txt, "A", int(s * 0.3), K, bg=col)

def cup(d, cx, base, w, h, col, lid=C):
    d.polygon([(S(cx - w / 2), S(base - h)), (S(cx + w / 2), S(base - h)),
               (S(cx + w * 0.38), S(base)), (S(cx - w * 0.38), S(base))], fill=col)
    rrect(d, cx - w * 0.56, base - h - 26, cx + w * 0.56, base - h + 4, 12, fill=lid)
    d.line([S(cx + w * 0.1), S(base - h - 26), S(cx + w * 0.22), S(base - h - 110)], fill=lid, width=S(12))

def b1(d, t):
    pop_line(d, t, 0.0, 540, 270, "¿POR QUÉ ELEGISTE", 120, C, dur=0.25)
    pop_line(d, t, 0.2, 540, 420, "EL MÁS CARO?", 150, Y, dur=0.25)
    slide_line(d, t, 0.45, 540, 555, "no fue tan libre como creés", 48, C, kind="SemiBold", dy=25)
    for k, (x, txt, col) in enumerate([(230, "$", C), (540, "$$", R), (850, "$$$", Y)]):
        e = back(prog(t, 0.7 + k * 0.18, 0.35))
        if e > 0.02:
            sw = math.sin(t * 3 + k) * 0.08
            tag(d, x, 960 + math.sin(t * 2.5 + k) * 12, 250 * e, txt, col, rot=sw)
    p = prog(t, 1.6, 0.3)
    if p > 0:
        d.line([S(540), S(1110), S(540), S(1110 + 120 * ease_out(p))], fill=R, width=S(10))
        text_c(d, 540, 1280, "¿y esta para qué está?", "SemiBold", 44, R, alpha=ease_out(p))
    stamp(d, t, 2.4, 540, 1620, 360, 95, "ES UNA TRAMPA", fill=R, ink=C, size=95)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "100 ESTUDIANTES", 120, C)
    pop_line(d, lt, 0.3, 540, 400, "2 OPCIONES", 150, Y)
    slide_line(d, lt, 0.55, 540, 510, "suscripción a una revista", 44, C, kind="SemiBold", dy=25)
    card(d, 290, 800, 400, 380, "SOLO WEB", "la barata", "$", back(prog(lt, 0.7, 0.35)))
    card(d, 790, 800, 400, 380, "SOLO PAPEL", "el doble de precio", "$$", back(prog(lt, 0.85, 0.35)))
    fr = 0.68 * ease_in_out(prog(lt, 1.4, 0.9))
    if lt > 1.4:
        rrect(d, 140, 1080, 940, 1150, 35, fill=(48, 48, 48))
        rrect(d, 140, 1080, 140 + 800 * fr, 1150, 35, fill=Y)
        text_c(d, 540, 1250, f"{int(round(fr * 100))}% ELIGIÓ SOLO WEB", "A", 100, C)
    slide_line(d, lt, 2.5, 540, 1370, "lo lógico: la más barata", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1440, "Dan Ariely, \"Predictably Irrational\" (2008)", 34, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "AGREGARON", 120, C)
    pop_line(d, lt, 0.3, 540, 400, "UNA TERCERA", 150, Y)
    card(d, 200, 760, 300, 360, "WEB", "sola", "$", back(prog(lt, 0.5, 0.3)))
    dec = prog(lt, 1.9, 0.2)
    card(d, 540, 760, 300, 360, "PAPEL", "solo", "$$", back(prog(lt, 0.6, 0.3)), decoy=dec)
    glow = 1 + 0.04 * math.sin(lt * 8) * prog(lt, 1.2, 0.2)
    card(d, 880, 760, 300 * glow, 360 * glow, "PAPEL+WEB", "las dos", "$$", back(prog(lt, 1.0, 0.35)), hl=True)
    slide_line(d, lt, 1.3, 540, 1020, "papel + web al MISMO precio que solo papel", 40, C, kind="SemiBold", dy=25)
    if dec > 0:
        sx, sy = shake(lt, 2.0, 0.35, 14)
        e = back(dec)
        rrect(d, 540 - 230 * e + sx, 1160 - 60 * e + sy, 540 + 230 * e + sx, 1160 + 60 * e + sy, 30, fill=R)
        text_c(d, 540 + sx, 1160 + sy, "SEÑUELO", "A", 80, C, scale=e, bg=R)
    slide_line(d, lt, 2.4, 540, 1300, "nadie la quiere: está para que compares", 42, C, kind="SemiBold", dy=25)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 260, "RESULTADO:", 120, C)
    base = 1150
    p = ease_in_out(prog(lt, 0.5, 1.2))
    web = lerp(68, 16, p); combo = lerp(0, 84, p)
    for x, val, lab, col in [(330, web, "solo web", (110, 110, 110)), (750, combo, "papel+web", Y)]:
        h = 6.5 * val
        rrect(d, x - 130, base - max(h, 8), x + 130, base, 20, fill=col)
        text_c(d, x, base - h - 60, f"{int(round(val))}%", "A", 90, C)
        text_c(d, x, base + 55, lab, "SemiBold", 42, C)
    d.line([S(150), S(base), S(930), S(base)], fill=C, width=S(6))
    sx, sy = shake(lt, 2.1, 0.35, 16)
    pop_line(d, lt, 1.9, 540 + sx, 1360 + sy, "84% FUE AL COMBO", 130, Y, dur=0.28)
    slide_line(d, lt, 2.4, 540, 1480, "y la web sola cayó de 68% a 16%", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1545, "mismas opciones de antes, solo sumaron una", 36, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 260, "SE LLAMA", 110, C)
    pop_line(d, lt, 0.3, 540, 400, "EFECTO SEÑUELO", 140, Y)
    slide_line(d, lt, 0.55, 540, 510, "y lo ves en cafés, combos y jugos", 44, C, kind="SemiBold", dy=25)
    base = 1060
    for k, (x, w, h, lab, pr) in enumerate([(230, 150, 190, "chico", "6,10"), (540, 175, 245, "mediano", "7,10"),
                                             (850, 210, 330, "grande", "7,50")]):
        e = back(prog(lt, 0.7 + k * 0.2, 0.35))
        if e > 0.02:
            col = R if (k == 1 and lt > 1.8) else (Y if k == 2 else C)
            cup(d, x, base, w * e, h * e, col)
            text_c(d, x, base + 50, lab, "SemiBold", 40, C)
            text_c(d, x, base + 115, "$" + pr, "A", 70, col)
    slide_line(d, lt, 1.9, 540, 1310, "el mediano está casi al precio del grande", 40, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.3, 540, 1430, "¡EL GRANDE PARECE REGALO!", 86, Y)
    slide_line(d, lt, 2.7, 540, 1530, "ejemplo en dólares: The Conversation (2019)", 34, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 140, C)
    slide_line(d, lt, 0.3, 540, 490, "TAPÁ LA OPCIÓN", 125, Y)
    slide_line(d, lt, 0.45, 540, 630, "QUE NO QUERÉS", 125, Y)
    slide_line(d, lt, 0.7, 540, 750, "¿igual elegirías la cara sin ella?", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.9, 0.35))
    if e > 0.02:
        tag(d, 540, 1010, 280 * e, "$$", R)
        ban(d, 540, 1010, 190 * e, ease_out(prog(lt, 1.2, 0.3)), width=26)
    pill(d, lt, 1.8, 540, 1340, 900, "¿TE PASÓ CON UN COMBO? SÍ O NO", fill=Y, ink=K, size=44, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.45, "tap")
ev(0.7, "pop", -0.5); ev(0.88, "pop"); ev(1.06, "pop", 0.5); ev(1.6, "swipe"); ev(2.4, "stamp")
ev(4.1, "tap", -0.3); ev(4.3, "pop", 0.3); ev(4.55, "tap"); ev(4.7, "pop", -0.4); ev(4.85, "pop", 0.4)
for k in range(8): ev(5.4 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(6.3, "thump"); ev(6.5, "tap"); ev(6.7, "tap", 0.2)
ev(8.1, "tap", -0.3); ev(8.3, "pop", 0.3); ev(8.5, "pop", -0.5); ev(8.6, "pop"); ev(9.0, "pop", 0.5)
ev(9.2, "shimmer", 0.5); ev(9.3, "tap"); ev(9.9, "stamp"); ev(10.4, "tap")
ev(12.1, "tap")
for k in range(10): ev(12.5 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(13.9, "thump"); ev(14.4, "tap"); ev(14.6, "tap")
ev(16.1, "tap", -0.3); ev(16.3, "pop", 0.3); ev(16.55, "tap")
ev(16.7, "pop", -0.5); ev(16.9, "pop"); ev(17.1, "pop", 0.5); ev(17.8, "click"); ev(17.9, "tap")
ev(18.3, "thump"); ev(18.7, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.7, "tap")
ev(20.9, "pop"); ev(21.2, "thump"); ev(21.8, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
