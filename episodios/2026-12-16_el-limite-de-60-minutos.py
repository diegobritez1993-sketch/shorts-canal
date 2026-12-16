"""Short 2026-12-16 15:00 — Cómo te enganchan las apps: el límite de 60 minutos de TikTok
Fuente: documentos internos de TikTok citados en la demanda del fiscal general de Kentucky (2024), revelados por NPR
("States probed TikTok for years. Here are the documents the app tried to keep secret", 11/10/2024).
- TikTok creó una herramienta con aviso predeterminado a los 60 minutos por día.
- Bajó el uso ~1,5 minutos: los adolescentes pasaron de ~108,5 a ~107 minutos por día.
- Un gerente de proyecto: "Our goal is not to reduce the time spent".
- Medían el éxito por "mejorar la confianza del público en TikTok vía cobertura en medios".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "docs. internos de TikTok, demanda de Kentucky (NPR 2024)"

def hourglass(d, cx, cy, s, sand, rot=0.0, col=C):
    """Reloj de arena; sand 0..1 = cuánta arena cayó abajo."""
    def P(x, y):
        ca, sa = math.cos(rot), math.sin(rot)
        return (S(cx + x * ca - y * sa), S(cy + x * sa + y * ca))
    w, h = s * 0.36, s * 0.5
    # arena arriba (triángulo que se achica)
    top = 1 - sand
    if top > 0.02:
        hh = h * 0.85 * top
        d.polygon([P(-w * 0.85 * top, -hh), P(w * 0.85 * top, -hh), P(0, -4)], fill=Y)
    # arena abajo (montaña que crece)
    if sand > 0.02:
        hh = h * 0.8 * sand
        d.polygon([P(-w * 0.85, h - 6), P(w * 0.85, h - 6), P(w * 0.5 * (1 - sand * 0.4), h - hh), P(-w * 0.5 * (1 - sand * 0.4), h - hh)], fill=Y)
    if 0.02 < sand < 0.98:
        d.line([P(0, 0), P(0, h - 10)], fill=Y, width=S(6))
    # vidrio
    d.line([P(-w, -h), P(0, 0), P(-w, h)], fill=col, width=S(10), joint="curve")
    d.line([P(w, -h), P(0, 0), P(w, h)], fill=col, width=S(10), joint="curve")
    for yy in (-h, h):
        d.line([P(-w - 30, yy), P(w + 30, yy)], fill=col, width=S(22))

def b1(d, t):
    sand = clamp(t / 3.6)
    rot = math.sin(t * 2.2) * 0.06
    hourglass(d, 540, 520, 560 * back(prog(t, 0, 0.4)) if t < 0.4 else 560, sand, rot)
    pop_line(d, t, 0.1, 540, 930, "¿EL LÍMITE DE", 140, C)
    pop_line(d, t, 0.35, 540, 1090, "60 MINUTOS", 190, Y)
    pop_line(d, t, 0.6, 540, 1250, "TE FRENA?", 150, C)
    slide_line(d, t, 1.4, 540, 1400, "lo que decían papeles internos de TikTok", 44, C, kind="SemiBold", dy=25)

def popup(d, cx, cy, w, p, mins):
    rrect(d, cx - w / 2 * p, cy - 130 * p, cx + w / 2 * p, cy + 130 * p, 36, fill=C)
    if p > 0.8:
        text_c(d, cx, cy - 62, f"YA VAS {mins} MIN", "A", 66, K, bg=C)
        text_c(d, cx, cy + 6, "¿seguís mirando?", "SemiBold", 34, K, bg=C)
        rrect(d, cx - 190, cy + 50, cx + 190, cy + 110, 30, fill=K)
        text_c(d, cx, cy + 80, "SEGUIR", "Black", 32, Y)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.05, 540, 250, "PUSIERON UN AVISO", 120, C)
    slide_line(d, lt, 0.25, 540, 370, "que salta a los 60 minutos por día", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.2, 0.4))
    if e > 0.02:
        phone(d, 540, 930, 440 * e, 820 * e, buzz=clamp((lt - 1.9) * 3) * (1 - clamp((lt - 2.6) * 2)), t=t)
        if e > 0.9:
            mins = int(min(60, ease_out(prog(lt, 0.5, 1.3)) * 60))
            text_c(d, 540, 760, f"{mins:02d}:00", "A", 120, Y, bg=K2)
            text_c(d, 540, 850, "minutos hoy", "SemiBold", 34, G, bg=K2)
    q = back(prog(lt, 1.9, 0.35))
    if q > 0.02:
        popup(d, 540, 1080, 560, q, 60)
    slide_line(d, lt, 2.6, 540, 1460, "y con un toque lo salteás", 46, Y, kind="Bold", dy=20)
    slide_line(d, lt, 2.8, 540, 1560, SRC, 30, G, kind="SemiBold", dy=15)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.05, 540, 280, "¿CUÁNTO BAJÓ EL USO?", 112, C)
    slide_line(d, lt, 0.25, 540, 390, "minutos por día de los adolescentes", 44, C, kind="SemiBold", dy=25)
    rows = [(640, "SIN AVISO", 108.5, 0.5, C), (1000, "CON AVISO", 107.0, 1.3, Y)]
    for y, lab, val, t0, col in rows:
        e = ease_out(prog(lt, t0, 0.3))
        if e <= 0: continue
        text_l(d, 110, y - 95, lab, "Black", 44, col)
        rrect(d, 110, y - 55, 970, y + 55, 28, fill=K2)
        p = ease_out(prog(lt, t0 + 0.1, 0.9))
        wbar = 860 * (val / 112) * p
        if wbar > 60: rrect(d, 110, y - 55, 110 + wbar, y + 55, 28, fill=col)
        num = f"{val * p:.1f}".replace(".", ",")
        if wbar > 300:
            text_c(d, 110 + wbar - 150, y, num, "A", 84, K, bg=col)
    slide_line(d, lt, 2.4, 540, 1270, "casi no se nota la diferencia", 50, C, kind="Bold", dy=20)
    slide_line(d, lt, 2.6, 540, 1400, SRC, 30, G, kind="SemiBold", dy=15)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.05, 540, 330, "BAJÓ APENAS", 150, C)
    stamp(d, lt, 0.7, 540, 660, 430, 150, "1,5 MINUTOS", fill=Y, ink=K, size=170)
    slide_line(d, lt, 1.3, 540, 900, "por día", 60, C, kind="Bold", dy=20)
    # reloj que apenas se mueve
    e = back(prog(lt, 1.5, 0.35))
    if e > 0.02:
        clock(d, 540, 1190, 170 * e, ease_out(prog(lt, 1.7, 1.0)), turns=0.025, fill_deg=9)
    slide_line(d, lt, 2.4, 540, 1450, "lo que duran 3 o 4 videos como este", 46, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.6, 540, 1530, SRC, 30, G, kind="SemiBold", dy=15)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.05, 540, 270, "¿Y EL OBJETIVO?", 140, C)
    p = back(prog(lt, 0.4, 0.4))
    if p > 0.02:
        rrect(d, 540 - 470 * p, 430, 540 + 470 * p, 870, 46, fill=K2, outline=R, width=8)
        if p > 0.8:
            text_c(d, 150, 500, "“", "A", 160, R, bg=K2)
            pop_line(d, lt, 0.7, 540, 590, "NO ES REDUCIR", 110, C, bg=K2)
            pop_line(d, lt, 0.9, 540, 710, "EL TIEMPO DE USO”", 96, Y, bg=K2)
            slide_line(d, lt, 1.2, 540, 810, "un gerente de proyecto de TikTok", 34, G, kind="SemiBold", bg=K2, dy=10)
    slide_line(d, lt, 1.8, 540, 1000, "y el éxito del aviso lo medían por", 46, C, kind="SemiBold", dy=20)
    pill(d, lt, 2.1, 540, 1120, 720, "LA BUENA PRENSA", fill=R, ink=C, size=54, h=110)
    slide_line(d, lt, 2.6, 540, 1280, SRC, 30, G, kind="SemiBold", dy=15)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 290, "PONÉ VOS", 150, C)
    slide_line(d, lt, 0.25, 540, 440, "EL LÍMITE", 160, Y)
    e = ease_out(prog(lt, 0.5, 0.3))
    if e > 0:
        q = ease_out(prog(lt, 0.9, 0.25))
        toggle_row(d, 110 - (1 - e) * 200, 600, "Límite de apps", q, sub="en los ajustes del celu")
    slide_line(d, lt, 1.2, 540, 850, "que te bloquee de verdad, no que te pregunte", 42, C, kind="SemiBold", dy=20)
    pill(d, lt, 1.8, 540, 1010, 820, "¿CUÁNTO LE DEDICÁS POR DÍA?", fill=Y, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "whoosh"); ev(0.1, "pop", -0.3); ev(0.35, "thump"); ev(0.6, "pop", 0.3); ev(1.4, "tap"); ev(0.5, "rustle")
ev(4.05, "tap"); ev(4.25, "tap"); ev(4.2, "pop")
for k in range(12): ev(4.5 + k * 0.11, "tick", 0.3 if k % 2 else -0.3)
ev(5.9, "buzz"); ev(5.95, "pop"); ev(6.6, "click"); ev(6.8, "tap")
ev(8.05, "tap"); ev(8.25, "tap"); ev(8.5, "pop", -0.3)
for k in range(8): ev(8.6 + k * 0.11, "tick", -0.2)
ev(9.3, "pop", 0.3)
for k in range(8): ev(9.4 + k * 0.11, "tick", 0.2)
ev(10.4, "tap"); ev(10.6, "tap")
ev(12.05, "tap"); ev(12.5, "whoosh"); ev(12.7, "stamp"); ev(13.3, "tap"); ev(13.5, "pop"); ev(13.8, "tick"); ev(14.4, "tap"); ev(14.6, "tap")
ev(16.05, "tap"); ev(16.4, "pop"); ev(16.7, "thump"); ev(16.9, "pop"); ev(17.2, "tap"); ev(17.8, "tap"); ev(18.1, "stamp"); ev(18.6, "tap")
ev(20.05, "tap"); ev(20.25, "pop"); ev(20.5, "swipe"); ev(20.9, "toggle"); ev(21.2, "tap"); ev(21.8, "click")

if __name__ == "__main__":
    main(BEATS_EP)
