"""Short 2026-11-30 15:00 — Cómo te enganchan las apps: las ventanitas de cookies están hechas para que aceptes.
Fuente: Nouwens, Liccardi, Veale, Karger y Kagal, "Dark Patterns after the GDPR: Scraping Consent Pop-ups and
Demonstrating their Influence", CHI 2020 (arXiv 2001.02479; nota MIT CSAIL).
- Revisaron las ventanitas de consentimiento (5 proveedores más usados) en los 10.000 sitios más visitados del Reino Unido (n=680).
- Solo 11,8% cumplía los requisitos mínimos según la ley europea; rechazar todo es "sustancialmente más difícil" que aceptar.
- Experimento de campo con 40 personas: sacar el botón de rechazar de la primera pantalla subió el consentimiento 22-23 puntos;
  poner controles más detallados en la primera pantalla lo bajó 8-20 puntos.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

TAN = (214, 160, 92)
CHOC = (92, 54, 30)

def cookie(d, cx, cy, r, bg=K, bite=True):
    circle(d, cx, cy, r, fill=TAN)
    for a, rr, s in [(0.3, 0.45, 0.12), (1.6, 0.55, 0.1), (2.7, 0.35, 0.13), (3.9, 0.6, 0.09), (5.0, 0.4, 0.11), (0, 0, 0.1)]:
        circle(d, cx + math.cos(a) * r * rr, cy + math.sin(a) * r * rr, r * s, fill=CHOC)
    if bite:
        for k in range(3):
            a = -0.55 + k * 0.32
            circle(d, cx + math.cos(a) * r * 1.02, cy + math.sin(a) * r * 1.02, r * 0.2, fill=bg)

def banner(d, cx, cy, w, e, t, reject_vis=True, glow=0.0):
    """Ventanita de cookies: ACEPTAR grande amarillo, 'configurar' chiquito y gris."""
    if e <= 0.02: return
    h = 520 * e
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    rrect(d, x0, y0, x1, y1, 40, fill=K2, outline=(70, 70, 70), width=4)
    if e < 0.9: return
    cookie(d, x0 + 110, y0 + 110, 60, bg=K2)
    text_l(d, x0 + 200, y0 + 90, "Usamos cookies", "Bold", 44, C)
    text_l(d, x0 + 200, y0 + 140, "para mejorar tu experiencia", "Medium", 32, G)
    pulse = 1 + 0.04 * math.sin(t * 7) * glow
    bw, bh = (w - 120) / 2 * pulse, 70 * pulse
    by = y0 + 300
    rrect(d, cx - bw, by - bh, cx + bw, by + bh, bh, fill=Y)
    text_c(d, cx, by, "ACEPTAR TODO", "Black", 52, K, bg=Y)
    if reject_vis:
        text_c(d, cx, y0 + 445, "configurar opciones", "Medium", 28, (90, 90, 90), bg=K2)

def finger(d, cx, cy, s, col=C):
    rrect(d, cx - s * 0.16, cy - s * 0.1, cx + s * 0.16, cy + s * 0.75, s * 0.16, fill=col)
    rrect(d, cx - s * 0.32, cy + s * 0.4, cx + s * 0.32, cy + s * 1.2, s * 0.25, fill=col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 270, "¿SIEMPRE TOCÁS", 140, C, dur=0.25)
    pop_line(d, t, 0.2, 540, 440, "\"ACEPTAR\"?", 170, Y, dur=0.25)
    slide_line(d, t, 0.45, 540, 580, "en las ventanitas de cookies", 48, C, kind="SemiBold", dy=25)
    e = back(prog(t, 0.6, 0.4))
    banner(d, 540, 990, 860, e, t, glow=1.0)
    p = ease_out(prog(t, 1.3, 0.5))
    if p > 0:
        tap = prog(t, 1.8, 0.15)
        finger(d, lerp(900, 660, p), lerp(1500, 1075, p) + 15 * math.sin(math.pi * tap), 150)
    stamp(d, t, 2.4, 540, 1640, 380, 95, "NO ES CASUALIDAD", fill=R, ink=C, size=90)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 270, "REVISARON", 110, C)
    pop_line(d, lt, 0.3, 540, 420, "680 VENTANITAS", 140, Y)
    slide_line(d, lt, 0.55, 540, 530, "de los 10.000 sitios más visitados", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.65, 540, 585, "del Reino Unido", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.7, 0.4))
    if e > 0.02:
        fr = 0.118 * ease_in_out(prog(lt, 1.1, 1.0))
        donut(d, 540, 930, 250 * e, fr, f"{fr * 100:.1f}%".replace(".", ","), col=GREEN)
    pop_line(d, lt, 2.2, 540, 1290, "SOLO 11,8% CUMPLÍA", 110, C)
    slide_line(d, lt, 2.5, 540, 1400, "lo mínimo que pide la ley europea", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1470, "Nouwens et al., MIT/UCL/Aarhus, CHI 2020", 36, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 270, "ACEPTAR:", 120, C)
    pop_line(d, lt, 0.3, 540, 410, "GRANDE Y A LA VISTA", 120, Y)
    # botones: aceptar gigante, rechazar se achica y se esconde
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        rrect(d, 540 - 360 * e, 620 - 85 * e, 540 + 360 * e, 620 + 85 * e, 85 * e, fill=Y)
        text_c(d, 540, 620, "ACEPTAR TODO", "Black", 62, K, scale=e, bg=Y)
    q = ease_in_out(prog(lt, 1.6, 0.9))
    p = ease_out(prog(lt, 1.2, 0.3))
    if p > 0:
        sc = lerp(1.0, 0.45, q)
        x = lerp(540, 820, q); y = lerp(830, 1010, q)
        col = mix((110, 110, 110), (45, 45, 45), q)
        rrect(d, x - 230 * sc, y - 50 * sc, x + 230 * sc, y + 50 * sc, 50 * sc, outline=col, width=4)
        text_c(d, x, y, "rechazar todo", "SemiBold", 40, col, scale=sc)
        if q > 0.6:
            text_c(d, 820, 1080, "¿dónde está?", "SemiBold", 34, R, alpha=clamp((q - 0.6) * 3))
    slide_line(d, lt, 1.0, 540, 1250, "RECHAZAR:", 120, C)
    pop_line(d, lt, 1.3, 540, 1390, "ESCONDIDO", 140, R)
    slide_line(d, lt, 2.4, 540, 1520, "\"mucho más difícil\" rechazar que aceptar", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.55, 540, 1580, "según el mismo estudio", 36, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 270, "PROBARON CON", 110, C)
    pop_line(d, lt, 0.3, 540, 410, "40 PERSONAS", 150, Y)
    slide_line(d, lt, 0.55, 540, 520, "sacaron \"rechazar\" de la primera pantalla", 42, C, kind="SemiBold", dy=25)
    # dos barras: con botón / sin botón
    base = 1200
    e = ease_out(prog(lt, 0.8, 0.3))
    if e > 0:
        h1 = 330 * e
        h2 = h1 + 230 * ease_in_out(prog(lt, 1.4, 0.9))
        rrect(d, 260, base - h1, 480, base, 20, fill=(90, 90, 90))
        rrect(d, 600, base - h2, 820, base, 20, fill=Y)
        text_c(d, 370, base + 50, "con botón", "SemiBold", 38, C)
        text_c(d, 710, base + 50, "sin botón", "SemiBold", 38, C)
        d.line([S(250), S(base), S(830), S(base)], fill=C, width=S(6))
    sx, sy = shake(lt, 2.3, 0.35, 16)
    pop_line(d, lt, 2.1, 540 + sx, 1390 + sy, "+22 PUNTOS", 180, Y, dur=0.28)
    slide_line(d, lt, 2.5, 540, 1520, "más gente aceptó (entre 22 y 23)", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.65, 540, 1580, "barras ilustrativas", 32, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "Y CON LAS OPCIONES", 110, C)
    pop_line(d, lt, 0.3, 540, 410, "A LA VISTA...", 140, Y)
    rows = [("Analíticas", 1.0), ("Publicidad", 1.4), ("Redes sociales", 1.8)]
    for k, (lab, t0) in enumerate(rows):
        p = ease_out(prog(lt, 0.5 + k * 0.15, 0.3))
        if p > 0:
            q = 1 - ease_in_out(prog(lt, t0, 0.25))
            toggle_row(d, 110 + (1 - p) * 300, 540 + k * 180, lab, q)
    pop_line(d, lt, 2.2, 540, 1180, "ACEPTARON MENOS", 130, GREEN)
    slide_line(d, lt, 2.5, 540, 1300, "de 8 a 20 puntos menos", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.65, 540, 1360, "cuando elegir era fácil", 46, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 140, C)
    slide_line(d, lt, 0.3, 540, 490, "ANTES DE ACEPTAR,", 120, Y)
    slide_line(d, lt, 0.45, 540, 630, "BUSCÁ \"RECHAZAR\"", 120, Y)
    slide_line(d, lt, 0.7, 540, 750, "o \"solo necesarias\" / \"configurar\"", 44, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.9, 0.35))
    if e > 0.02:
        cookie(d, 540, 1010, 150 * e)
        ban(d, 540, 1010, 190 * e, ease_out(prog(lt, 1.2, 0.3)), width=26)
    pill(d, lt, 1.8, 540, 1340, 860, "¿VOS ACEPTÁS SIN LEER? SÍ O NO", fill=Y, ink=K, size=44, h=110)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.45, "tap")
ev(0.6, "pop"); ev(1.8, "click", 0.4); ev(2.4, "stamp")
ev(4.1, "tap", -0.3); ev(4.3, "thump"); ev(4.55, "tap", 0.3); ev(4.65, "tap", -0.3); ev(4.7, "pop")
for k in range(9): ev(5.1 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(6.2, "thump"); ev(6.5, "tap"); ev(6.7, "tap", 0.2)
ev(8.1, "tap", -0.3); ev(8.3, "pop", 0.3); ev(8.4, "thump"); ev(9.0, "tap"); ev(9.2, "pop", 0.4)
ev(9.3, "pop", -0.2); ev(9.6, "swipe", 0.6); ev(10.4, "tap", 0.2); ev(10.55, "tap")
ev(12.1, "tap", -0.3); ev(12.3, "pop", 0.3); ev(12.55, "tap")
ev(12.8, "pop", -0.4)
for k in range(7): ev(13.4 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(14.1, "stamp"); ev(14.5, "tap"); ev(14.65, "tap")
ev(16.1, "tap", -0.3); ev(16.3, "pop", 0.3)
for k in range(3): ev(16.5 + k * 0.15, "swipe", 0.4)
ev(17.0, "toggle", 0.3); ev(17.4, "toggle", 0.3); ev(17.8, "toggle", 0.3)
ev(18.2, "thump"); ev(18.5, "tap"); ev(18.65, "tap")
ev(20.1, "tap"); ev(20.3, "pop", -0.2); ev(20.45, "pop", 0.2); ev(20.7, "tap")
ev(20.9, "pop"); ev(21.2, "thump"); ev(21.8, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
