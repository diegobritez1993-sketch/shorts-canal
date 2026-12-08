"""Short 2026-12-08 15:00 — Cómo te enganchan las apps: publicidad encubierta de influencers.
Fuente: Comisión Europea + red de autoridades de consumo (CPC), "influencer sweep", comunicado 14/02/2024
(vía RTÉ 14/02/2024, Law Society Gazette Ireland feb. 2024, Eunews 14/02/2024).
576 influencers revisados (22 países de la UE + Noruega e Islandia). 97% publicaba contenido comercial;
solo 20% lo indicaba sistemáticamente como publicidad. 119 promocionaban actividades "no saludables o peligrosas"
(comida chatarra, alcohol, tratamientos médicos/estéticos, apuestas, cripto). 358 iban a ser contactados por las
autoridades. Reynders: "muchos de sus seguidores son menores".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

SRC = "Comisión Europea y autoridades de consumo, feb. 2024"

def post_card(d, cx, cy, w, h, col_img=Y, tag=None, tag_col=GREEN, q=1.0):
    """Tarjeta de posteo: avatar, nombre, foto, corazón. tag = etiqueta 'PUBLICIDAD' (q 0..1)."""
    x0, y0, x1, y1 = cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2
    rrect(d, x0, y0, x1, y1, 26, fill=K2, outline=(70, 70, 70), width=4)
    ar = w * 0.07
    circle(d, x0 + w * 0.12, y0 + h * 0.1, ar + 6, outline=Y, width=5)
    circle(d, x0 + w * 0.12, y0 + h * 0.1, ar, fill=C)
    rrect(d, x0 + w * 0.24, y0 + h * 0.08, x0 + w * 0.62, y0 + h * 0.12, 8, fill=(110, 110, 110))
    rrect(d, x0 + w * 0.06, y0 + h * 0.2, x1 - w * 0.06, y0 + h * 0.8, 18, fill=col_img)
    # "producto" dentro de la foto (frasco genérico)
    bx, by = cx, y0 + h * 0.52
    rrect(d, bx - w * 0.1, by - h * 0.12, bx + w * 0.1, by + h * 0.18, 16, fill=K)
    rrect(d, bx - w * 0.06, by - h * 0.2, bx + w * 0.06, by - h * 0.12, 6, fill=K)
    heart(d, x0 + w * 0.13, y1 - h * 0.1, w * 0.12, R)
    if tag and q > 0:
        tw = w * 0.5 * ease_out(q)
        rrect(d, x1 - w * 0.06 - tw, y1 - h * 0.15, x1 - w * 0.06, y1 - h * 0.05, 20, fill=tag_col)
        if q > 0.6:
            text_c(d, x1 - w * 0.06 - tw / 2, y1 - h * 0.1, tag, "Black", int(w * 0.07), K if tag_col != R else C, bg=tag_col)

def b1(d, t):
    pop_line(d, t, 0.0, 540, 250, "¿TE ESTÁ", 160, C, dur=0.2)
    pop_line(d, t, 0.15, 540, 410, "VENDIENDO ALGO?", 140, Y, dur=0.2)
    e = back(prog(t, 0.3, 0.4))
    if e > 0.02:
        post_card(d, 540, 820, 520 * e, 560 * e, tag="$$$", tag_col=R, q=prog(t, 1.3, 0.3))
    slide_line(d, t, 1.8, 540, 1190, "ese posteo \"casual\" de tu influencer favorito", 44, C, kind="SemiBold", dy=25)
    pill(d, t, 2.4, 540, 1320, 820, "OJO: CASI SIEMPRE SÍ", fill=R, ink=C, size=44, h=100)

def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 240, "576 INFLUENCERS", 130, C)
    slide_line(d, lt, 0.3, 540, 350, "revisados por la Comisión Europea", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.4, 540, 410, "en 24 países (2024)", 44, Y, kind="SemiBold", dy=25)
    # avatares con aro de "historia" que aparecen en grilla
    n = int(clamp((lt - 0.4) / 1.4) * 35)
    for k in range(n):
        x = 180 + (k % 7) * 120
        y = 560 + (k // 7) * 125
        circle(d, x, y, 48, outline=Y if k % 3 else R, width=6)
        person(d, x, y + 12, 80, C)
    pop_line(d, lt, 2.1, 540, 1260, "LUPA SOBRE CADA POSTEO", 90, C)
    slide_line(d, lt, 2.5, 540, 1360, "fashion, belleza, comida, viajes, fitness", 42, Y, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.7, 540, 1440, SRC, 28, G, kind="SemiBold", dy=20)

def b3(d, t):
    lt = t - 8
    pop_line(d, lt, 0.1, 540, 240, "¿CUÁNTOS VENDÍAN?", 120, C)
    q = ease_out(prog(lt, 0.4, 1.5))
    e = back(prog(lt, 0.3, 0.35))
    if e > 0.02:
        donut(d, 540, 680, 270 * e, 0.97 * q, f"{int(round(97 * q))}%", col=Y)
    sx, sy = shake(lt, 2.1, 0.3, 14)
    pop_line(d, lt, 2.0, 540 + sx, 1080 + sy, "97 DE CADA 100", 120, Y)
    slide_line(d, lt, 2.3, 540, 1190, "publicaba contenido comercial:", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.45, 540, 1255, "marcas, productos, códigos, links", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.7, 540, 1340, SRC, 28, G, kind="SemiBold", dy=20)

def b4(d, t):
    lt = t - 12
    pop_line(d, lt, 0.1, 540, 240, "PERO SOLO 1 DE 5", 130, C)
    slide_line(d, lt, 0.3, 540, 350, "lo marcaba siempre como publicidad (20%)", 44, Y, kind="SemiBold", dy=25)
    for k in range(5):
        p = prog(lt, 0.45 + k * 0.18, 0.3)
        if p <= 0: continue
        s = back(p)
        cx = 140 + k * 200
        post_card(d, cx, 680, 180 * s, 300 * s, col_img=(70, 70, 70) if k else Y)
        if k == 0:
            q = prog(lt, 1.6, 0.3)
            if q > 0:
                rrect(d, cx - 95, 860, cx + 95, 920, 20, fill=GREEN)
                text_c(d, cx, 890, "PUBLICIDAD", "Black", 22, K, bg=GREEN)
        else:
            q = prog(lt, 1.7 + k * 0.1, 0.25)
            if q > 0:
                text_c(d, cx, 890, "¿...?", "Black", 50, R, scale=back(q))
    sx, sy = shake(lt, 2.4, 0.3, 14)
    stamp(d, lt, 2.2, 540 + sx, 1110 + sy, 420, 95, "LOS DEMÁS, A VECES O NUNCA", fill=R, ink=C, size=62)
    slide_line(d, lt, 2.6, 540, 1260, "y vos lo ves como un consejo de amigo", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.75, 540, 1340, SRC, 28, G, kind="SemiBold", dy=20)

def b5(d, t):
    lt = t - 16
    pop_line(d, lt, 0.1, 540, 240, "Y 119 PROMOCIONABAN", 110, C)
    pop_line(d, lt, 0.3, 540, 360, "COSAS RIESGOSAS", 130, R)
    items = ["COMIDA CHATARRA", "ALCOHOL", "APUESTAS", "CRIPTO", "TRATAMIENTOS ESTÉTICOS"]
    for k, it in enumerate(items):
        p = prog(lt, 0.6 + k * 0.22, 0.3)
        if p <= 0: continue
        e = ease_out(p)
        y = 520 + k * 105
        x = 540 + (1 - e) * (300 if k % 2 else -300)
        warning(d, x - 380, y, 70)
        text_l(d, x - 320, y, it, "Black", 48, C)
    pop_line(d, lt, 2.2, 540, 1130, "\"MUCHOS DE SUS SEGUIDORES", 70, Y)
    pop_line(d, lt, 2.35, 540, 1215, "SON MENORES\"", 90, Y)
    slide_line(d, lt, 2.6, 540, 1305, "Didier Reynders, comisario europeo de Justicia", 34, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.75, 540, 1365, SRC, 28, G, kind="SemiBold", dy=20)

def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 250, "BUSCÁ LA ETIQUETA", 120, C)
    pill(d, lt, 0.4, 540, 390, 980, "#PUBLICIDAD · COLABORACIÓN PAGADA", fill=GREEN, ink=K, size=34, h=100)
    slide_line(d, lt, 0.8, 540, 510, "si no dice nada y te vende algo: desconfiá", 44, Y, kind="SemiBold", dy=25)
    pop_line(d, lt, 1.4, 540, 760, "¿TE COMPRASTE ALGO", 110, C)
    pop_line(d, lt, 1.6, 540, 880, "POR UN INFLUENCER?", 110, Y)
    pill(d, lt, 2.1, 540, 1040, 600, "COMENTÁ: SÍ O NO", fill=C, ink=K, size=44, h=100)

BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "stamp"); ev(0.15, "pop"); ev(0.3, "pop", 0.2); ev(1.3, "ding", 0.3)
ev(1.8, "tap"); ev(2.4, "buzz"); ev(2.45, "pop")
ev(4.1, "tap"); ev(4.3, "tap", 0.3); ev(4.4, "tap", -0.3)
for k in range(12): ev(4.45 + k * 0.12, "pop", -0.5 + (k % 7) * 0.16)
ev(6.1, "whoosh"); ev(6.5, "tap"); ev(6.7, "tap")
ev(8.1, "pop"); ev(8.3, "pop", 0.2)
for k in range(14): ev(8.45 + k * 0.1, "tick", 0.2)
ev(10.0, "thump"); ev(10.3, "tap"); ev(10.45, "tap"); ev(10.7, "tap")
ev(12.1, "pop"); ev(12.3, "tap", 0.3)
for k in range(5): ev(12.45 + k * 0.18, "pop", -0.6 + k * 0.3)
ev(13.6, "ding", -0.6)
for k in range(4): ev(13.8 + k * 0.1, "tap", -0.2 + k * 0.2)
ev(14.0, "whoosh"); ev(14.2, "stamp"); ev(14.4, "thump"); ev(14.6, "tap"); ev(14.75, "tap")
ev(16.1, "pop"); ev(16.3, "thump")
for k in range(5): ev(16.6 + k * 0.22, "swipe", -0.4 + k * 0.2)
ev(18.2, "pop", -0.2); ev(18.35, "pop", 0.2); ev(18.6, "tap"); ev(18.75, "tap")
ev(20.1, "tap"); ev(20.4, "pop"); ev(20.8, "tap"); ev(21.4, "pop"); ev(21.6, "pop", 0.2); ev(22.1, "ding")

if __name__ == "__main__":
    main(BEATS_EP)
