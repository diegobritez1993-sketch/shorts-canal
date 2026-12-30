"""Short 2026-12-30 15:00 — Cómo te enganchan las apps.
¿Te siguen de app en app? La ventanita de rastreo del iPhone (App Tracking Transparency, iOS 14.5, abr. 2021):
en las primeras semanas solo 4% de los usuarios de EE.UU. permitió el rastreo (2,5 M usuarios activos diarios)
y 12% en el mundo (5,3 M). Fuente: Flurry Analytics, mayo 2021 (vía MacRumors 07/05/2021, Engadget).
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

APPC = [(255, 99, 71), (90, 140, 255), (52, 199, 89), (190, 110, 255)]

def app_tile(d, cx, cy, s, col, glyph=0):
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.24, fill=col)
    if glyph == 0:
        circle(d, cx, cy, s * 0.22, outline=C, width=max(2, int(s * 0.07)))
    elif glyph == 1:
        d.polygon([(S(cx - s * 0.15), S(cy - s * 0.22)), (S(cx - s * 0.15), S(cy + s * 0.22)), (S(cx + s * 0.22), S(cy))], fill=C)
    elif glyph == 2:
        rrect(d, cx - s * 0.24, cy - s * 0.18, cx + s * 0.24, cy + s * 0.18, s * 0.06, outline=C, width=max(2, int(s * 0.06)))
    else:
        heart(d, cx, cy + s * 0.03, s * 0.5, C)

def eye(d, cx, cy, s, look=0.0, col=C):
    d.ellipse([S(cx - s), S(cy - s * 0.55), S(cx + s), S(cy + s * 0.55)], fill=col)
    circle(d, cx + look * s * 0.4, cy, s * 0.36, fill=K)
    circle(d, cx + look * s * 0.4 + s * 0.12, cy - s * 0.12, s * 0.1, fill=col)

def b1(d, t):
    # tres apps y un ojo que salta de una a otra dejando huellas punteadas
    pts = [(220, 720), (540, 560), (860, 720)]
    for k, (x, y) in enumerate(pts):
        e = back(prog(t, 0.05 + k * 0.12, 0.35))
        if e > 0.02: app_tile(d, x, y, 200 * e, APPC[k], k)
    pr = clamp(t / 3.6)
    seg = min(1, int(pr * 2)); sp = (pr * 2) - seg
    for k in range(2):
        a, b = pts[k], pts[k + 1]
        lim = 1.0 if k < seg else (sp if k == seg else 0)
        n = 9
        for j in range(n):
            q = j / n
            if q <= lim:
                x = lerp(a[0], b[0], q); y = lerp(a[1], b[1], q) - math.sin(q * math.pi) * 120
                circle(d, x, y, 9, fill=Y)
    x = lerp(pts[seg][0], pts[seg + 1][0], sp); y = lerp(pts[seg][1], pts[seg + 1][1], sp) - math.sin(sp * math.pi) * 120
    if t > 0.3: eye(d, x, y - 150, 60, math.sin(t * 3))
    pop_line(d, t, 0.4, 540, 1050, "¿TE SIGUEN", 160, C)
    pop_line(d, t, 0.7, 540, 1220, "DE APP EN APP?", 150, Y)
    slide_line(d, t, 1.5, 540, 1370, "lo que hacés en una, lo sabe otra", 46, C, kind="SemiBold", dy=25)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 260, "EN 2021 EL IPHONE", 110, C)
    slide_line(d, lt, 0.3, 540, 380, "EMPEZÓ A PREGUNTAR", 110, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        w, h = 820 * e, 620 * e
        x0, y0 = 540 - w / 2, 960 - h / 2
        rrect(d, x0, y0, x0 + w, y0 + h, 50 * e, fill=(38, 38, 40))
        if e > 0.9:
            text_c(d, 540, y0 + 100, "¿Permitir que esta app", "Bold", 46, C, bg=(38, 38, 40))
            text_c(d, 540, y0 + 160, "rastree tu actividad", "Bold", 46, C, bg=(38, 38, 40))
            text_c(d, 540, y0 + 220, "en otras apps?", "Bold", 46, C, bg=(38, 38, 40))
            d.line([S(x0 + 30), S(y0 + 300), S(x0 + w - 30), S(y0 + 300)], fill=(70, 70, 72), width=S(3))
            press = prog(lt, 2.1, 0.25)
            selc = mix((38, 38, 40), (60, 90, 60), press)
            rrect(d, x0 + 40, y0 + 330, x0 + w - 40, y0 + 440, 30, fill=selc)
            text_c(d, 540, y0 + 385, "Pedir que no rastree", "Bold", 46, mix(C, GREEN, press), bg=selc)
            text_c(d, 540, y0 + 520, "Permitir", "Bold", 46, G, bg=(38, 38, 40))
            # dedo que toca
            fy = lerp(1500, y0 + 400, ease_out(prog(lt, 1.4, 0.7)))
            if lt > 1.4:
                circle(d, 850, fy, 46, fill=Y)
                rrect(d, 820, fy, 880, fy + 220, 30, fill=Y)
            if press > 0.5:
                circle(d, 850, y0 + 400, 46 + 60 * prog(lt, 2.1, 0.5), outline=mix(K, Y, 1 - prog(lt, 2.1, 0.5)), width=6)
    slide_line(d, lt, 2.6, 540, 1560, "ventanita de iOS 14.5, abril 2021", 44, C, kind="SemiBold", dy=25)

def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 260, "EN ESTADOS UNIDOS", 110, C)
    slide_line(d, lt, 0.3, 540, 370, "permitió el rastreo:", 50, C, kind="SemiBold", dy=25)
    # grilla 10x10: 4 verdes (sí), 96 rojas (no)
    for i in range(100):
        r, c = divmod(i, 10)
        e = back(prog(lt, 0.4 + i * 0.012, 0.25))
        if e < 0.02: continue
        x, y = 270 + c * 60, 470 + r * 60
        col = GREEN if i in (0, 1, 2, 3) else mix(K, R, clamp((lt - 1.8) * 2))
        if lt < 1.8 and i not in (0, 1, 2, 3): col = (70, 70, 70)
        circle(d, x, y, 22 * e, fill=col)
    sx, sy = shake(lt, 2.1, 0.35, 16)
    pop_line(d, lt, 1.9, 540 + sx, 1200 + sy, "SOLO 4%", 210, Y, dur=0.28)
    pop_line(d, lt, 2.3, 540, 1360, "96 DE CADA 100: NO", 110, R)
    slide_line(d, lt, 2.6, 540, 1470, "primeras semanas, 2,5 millones de usuarios", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1530, "Flurry Analytics, mayo 2021", 36, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 280, "Y EN EL MUNDO", 130, C)
    e = back(prog(lt, 0.3, 0.4))
    if e > 0.02:
        fr = 0.12 * ease_in_out(prog(lt, 0.6, 1.0))
        donut(d, 540, 780, 300 * e, fr, f"{int(round(fr * 100))}%", col=GREEN)
    pop_line(d, lt, 1.8, 540, 1210, "SOLO 12% DIJO SÍ", 130, Y)
    pop_line(d, lt, 2.3, 540, 1350, "CASI 9 DE CADA 10: NO", 100, R)
    slide_line(d, lt, 2.7, 540, 1460, "5,3 millones de usuarios, Flurry 2021", 36, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "¿PARA QUÉ", 140, C)
    slide_line(d, lt, 0.3, 540, 420, "TE SIGUEN?", 140, Y)
    phone(d, 540, 900, 260, 460)
    # anuncios que vuelan hacia el celu
    for k in range(5):
        p = prog(lt, 0.6 + k * 0.3, 0.7)
        if p <= 0 or p >= 1: continue
        a = k * 1.3 + 0.4
        sx_, sy_ = 540 + math.cos(a) * 520, 900 + math.sin(a) * 520
        x, y = lerp(sx_, 540, ease_in_out(p)), lerp(sy_, 900, ease_in_out(p))
        s = 150 * (1 - 0.6 * p)
        rrect(d, x - s / 2, y - s * 0.35, x + s / 2, y + s * 0.35, 14, fill=Y)
        text_c(d, x, y, "AD", "Black", int(s * 0.3), K, bg=Y)
    pop_line(d, lt, 2.0, 540, 1290, "PARA VENDERTE", 130, C)
    pop_line(d, lt, 2.2, 540, 1430, "ANUNCIOS", 150, Y)
    slide_line(d, lt, 2.6, 540, 1550, "con lo que hiciste en otras apps y webs", 42, C, kind="SemiBold", dy=25)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "EL TRUCO:", 140, C)
    slide_line(d, lt, 0.3, 540, 470, "APAGALO", 160, Y)
    e = ease_out(prog(lt, 0.5, 0.3))
    if e > 0:
        q = 1 - ease_in_out(prog(lt, 1.2, 0.4))
        toggle_row(d, 110, 600 + 40 * (1 - e), "Pedir rastreo", q)
    slide_line(d, lt, 0.9, 540, 820, "iPhone: Ajustes > Privacidad > Rastreo", 42, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.7, 540, 930, "en Android: borrá tu", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 1.8, 540, 990, "ID de publicidad (Ajustes > Privacidad)", 42, C, kind="SemiBold", dy=25)
    pop_line(d, lt, 2.2, 540, 1220, "¿VOS LO PERMITÍS?", 120, Y)
    pop_line(d, lt, 2.45, 540, 1360, "SÍ O NO", 110, C)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.05, "pop", -0.5); ev(0.17, "pop", 0.0); ev(0.29, "pop", 0.5)
for k in range(9): ev(0.3 + k * 0.38, "tap", -0.6 + k * 0.15)
ev(0.4, "thump"); ev(0.7, "pop", 0.3); ev(1.5, "tap")
ev(4.1, "tap", -0.3); ev(4.3, "tap", 0.3); ev(4.5, "whoosh"); ev(5.4, "swipe", 0.4); ev(6.1, "click"); ev(6.15, "ding"); ev(6.6, "tap")
ev(8.1, "tap"); ev(8.3, "tap")
for k in range(12): ev(8.4 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(9.9, "stamp"); ev(10.3, "thump"); ev(10.6, "tap")
ev(12.1, "tap"); ev(12.3, "pop")
for k in range(8): ev(12.6 + k * 0.12, "tick", 0.3 if k % 2 else -0.3)
ev(13.8, "thump"); ev(14.3, "pop"); ev(14.7, "tap")
ev(16.1, "tap"); ev(16.3, "tap")
for k in range(5): ev(16.6 + k * 0.3, "whoosh", -0.5 + k * 0.25)
ev(18.0, "pop"); ev(18.2, "thump"); ev(18.6, "tap")
ev(20.1, "tap"); ev(20.3, "pop"); ev(20.5, "swipe"); ev(21.2, "toggle"); ev(21.7, "tap"); ev(21.8, "tap"); ev(22.2, "pop"); ev(22.45, "thump")

if __name__ == "__main__":
    main(BEATS_EP)
