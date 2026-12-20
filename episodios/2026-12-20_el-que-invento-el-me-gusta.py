"""Short 2026-12-20 15:00 — Cómo te enganchan las apps: el que inventó el "me gusta" se bloqueó las apps.

Fuente: Paul Lewis, "'Our minds can be hijacked': the tech insiders who fear a smartphone dystopia",
The Guardian, 06/10/2017. Justin Rosenstein (co-creador del botón "me gusta" de Facebook): los likes son
"bright dings of pseudo-pleasure"; le pidió a su asistente un control parental para no poder bajar apps;
bloqueó Reddit en su compu y se prohibió Snapchat. Loren Brichter (inventor de "deslizar para actualizar"):
"Pull-to-refresh is addictive", "I agree 100%" con la comparación con la tragamonedas; dice que no fue su intención.
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "The Guardian, 2017"


def padlock(d, cx, cy, s, col=Y, ink=K, open_p=0.0):
    """Candado genérico; open_p 0 = cerrado, 1 = arco levantado."""
    lift = s * 0.25 * open_p
    d.arc([S(cx - s * 0.3), S(cy - s * 0.75 - lift), S(cx + s * 0.3), S(cy - s * 0.05 - lift)], 180, 360,
          fill=col, width=int(S(max(4, s * 0.1))))
    d.line([S(cx - s * 0.3 + s * 0.05), S(cy - s * 0.4 - lift), S(cx - s * 0.3 + s * 0.05), S(cy - s * 0.15)],
           fill=col, width=int(S(max(4, s * 0.1))))
    d.line([S(cx + s * 0.3 - s * 0.05), S(cy - s * 0.4 - lift), S(cx + s * 0.3 - s * 0.05), S(cy - s * 0.15)],
           fill=col, width=int(S(max(4, s * 0.1))))
    rrect(d, cx - s * 0.45, cy - s * 0.2, cx + s * 0.45, cy + s * 0.45, s * 0.08, fill=col)
    circle(d, cx, cy + s * 0.07, s * 0.08, fill=ink)
    rrect(d, cx - s * 0.03, cy + s * 0.07, cx + s * 0.03, cy + s * 0.27, s * 0.02, fill=ink)


def sparkle(d, cx, cy, r, col):
    pts = []
    for k in range(8):
        a = k * math.pi / 4
        rr = r if k % 2 == 0 else r * 0.28
        pts.append((S(cx + math.cos(a) * rr), S(cy + math.sin(a) * rr)))
    d.polygon(pts, fill=col)


def arrow_down(d, cx, y0, y1, col, w=16):
    d.line([S(cx), S(y0), S(cx), S(y1)], fill=col, width=S(w))
    d.polygon([(S(cx - w * 2.2), S(y1 - w * 2)), (S(cx + w * 2.2), S(y1 - w * 2)), (S(cx), S(y1 + w * 1.5))], fill=col)


def b1(d, t):
    pop_line(d, t, 0.0, 540, 300, "EL QUE INVENTÓ", 130, C)
    pop_line(d, t, 0.2, 540, 450, "EL \"ME GUSTA\"", 140, Y)
    e = back(prog(t, 0.4, 0.4))
    beat = 1 + 0.06 * math.sin(t * 9)
    if e > 0.02:
        heart(d, 540, 820, 380 * e * beat, R)
    # cae un candado sobre el corazón
    pl = prog(t, 1.4, 0.35)
    if pl > 0:
        y = lerp(300, 900, ease_out(pl))
        sx, sy = shake(t, 1.75, 0.3, 14)
        padlock(d, 540 + sx, y + sy, 260)
    pop_line(d, t, 2.0, 540, 1220, "SE BLOQUEÓ", 150, C)
    pop_line(d, t, 2.25, 540, 1380, "LAS APPS", 170, Y)
    slide_line(d, t, 2.9, 540, 1530, "y no es el único", 50, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    pill(d, lt, 0.1, 540, 280, 680, "JUSTIN ROSENSTEIN", fill=Y, ink=K, size=48, h=100)
    slide_line(d, lt, 0.4, 540, 395, "uno de los creadores del botón", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 0.55, 540, 455, "\"me gusta\" de Facebook", 46, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        heart(d, 540, 780, 240 * e, R)
        for k, (dx, dy, r) in enumerate([(-230, -110, 50), (220, -150, 40), (250, 90, 55), (-250, 120, 38), (0, -230, 34)]):
            tw = 0.6 + 0.4 * math.sin(lt * 7 + k * 1.7)
            sparkle(d, 540 + dx, 780 + dy, r * e * tw, Y)
    slide_line(d, lt, 1.4, 540, 1060, "LOS LIKES SON", 110, C)
    pop_line(d, lt, 1.8, 540, 1200, "\"DESTELLOS DE", 120, Y)
    pop_line(d, lt, 2.1, 540, 1340, "PSEUDOPLACER\"", 130, Y)
    slide_line(d, lt, 2.6, 540, 1470, "eso dijo él mismo", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1540, FUENTE, 36, G, kind="SemiBold", dy=20)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 290, "LE PIDIÓ A", 120, C)
    slide_line(d, lt, 0.25, 540, 420, "SU ASISTENTE", 120, C)
    pop_line(d, lt, 0.5, 540, 580, "UN CONTROL PARENTAL", 96, Y)
    e = ease_out(prog(lt, 0.7, 0.4))
    if e > 0.02:
        q = 1 - ease_in_out(prog(lt, 1.5, 0.5))
        toggle_row(d, 110 + (1 - e) * 200, 720, "Instalar apps", q, sub="permitido" if q > 0.5 else "bloqueado")
    stamp(d, lt, 2.2, 540, 1110, 400, 95, "PARA ÉL MISMO", fill=R, ink=C, size=100)
    slide_line(d, lt, 2.6, 540, 1290, "así no podía bajarse ninguna app", 46, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.8, 540, 1360, FUENTE, 36, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 300, "Y NO TERMINA AHÍ", 120, C)
    items = [("BLOQUEÓ REDDIT", "en su compu", 0.5), ("SE PROHIBIÓ SNAPCHAT", "en el celu", 1.3)]
    for k, (txt, sub, t0) in enumerate(items):
        y = 560 + k * 330
        p = prog(lt, t0, 0.3)
        if p > 0:
            e = ease_out(p)
            rrect(d, 60 + (1 - e) * 120, y - 120, 1020, y + 120, 40, fill=K2)
            text_c(d, 540, y - 25, txt, "A", 84, C, alpha=e, bg=K2)
            text_c(d, 540, y + 65, sub, "SemiBold", 42, G, alpha=e, bg=K2)
            s = prog(lt, t0 + 0.45, 0.3)
            if s > 0:
                d.line([S(130), S(y - 25), S(lerp(130, 950, ease_out(s))), S(y - 25)], fill=R, width=S(9))
    pop_line(d, lt, 2.3, 540, 1300, "EL QUE LAS HIZO", 120, C)
    pop_line(d, lt, 2.5, 540, 1430, "SE CUIDA DE ELLAS", 130, Y)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 270, "EL QUE INVENTÓ", 110, C)
    pop_line(d, lt, 0.3, 540, 400, "\"DESLIZAR PARA", 110, Y)
    pop_line(d, lt, 0.45, 540, 520, "ACTUALIZAR\"", 110, Y)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        phone(d, 540, 900, 300 * e, 520 * e)
        pull = ease_in_out(prog((lt - 0.9) % 1.0, 0, 0.6)) if lt > 0.9 else 0
        if e > 0.9:
            arrow_down(d, 540, 720, 760 + pull * 140, Y)
            # ruedita de carga
            for k in range(8):
                a = k / 8 * math.tau + lt * 6
                col = mix(K2, C, (k + 1) / 8)
                circle(d, 540 + math.cos(a) * 50, 1040 + math.sin(a) * 50, 12, fill=col)
    stamp(d, lt, 2.0, 540, 1310, 300, 100, "ES ADICTIVO", fill=R, ink=C, size=120)
    slide_line(d, lt, 2.4, 540, 1480, "lo admitió Loren Brichter, su creador", 44, C, kind="SemiBold", dy=25)
    slide_line(d, lt, 2.6, 540, 1545, FUENTE, 36, G, kind="SemiBold", dy=20)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.1, 540, 330, "SI ELLOS", 130, C)
    slide_line(d, lt, 0.25, 540, 470, "SE PONEN LÍMITES...", 120, C)
    e = back(prog(lt, 0.5, 0.4))
    if e > 0.02:
        padlock(d, 540, 760, 230 * e, col=Y)
    pop_line(d, lt, 1.2, 540, 1060, "¿VOS QUÉ APP", 140, Y)
    pop_line(d, lt, 1.45, 540, 1210, "TE BORRARÍAS?", 140, Y)
    slide_line(d, lt, 1.9, 540, 1350, "contame en los comentarios", 48, C, kind="SemiBold", dy=25)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "pop", -0.2); ev(0.2, "pop", 0.2); ev(0.4, "shimmer")
ev(1.45, "whoosh", 0); ev(1.75, "thump"); ev(1.8, "click", 0.3)
ev(2.0, "pop", -0.2); ev(2.25, "thump"); ev(2.9, "tap")
ev(4.1, "pop"); ev(4.4, "tap", -0.3); ev(4.55, "tap", 0.3); ev(4.6, "shimmer"); ev(4.7, "ding")
ev(5.4, "tap"); ev(5.8, "pop", -0.2); ev(6.1, "thump"); ev(6.6, "tap"); ev(6.8, "tap", 0.2)
ev(8.1, "tap", -0.3); ev(8.25, "tap", 0.3); ev(8.5, "pop"); ev(8.7, "swipe")
ev(9.6, "toggle"); ev(10.0, "stamp"); ev(10.2, "thump"); ev(10.6, "tap"); ev(10.8, "tap", 0.2)
ev(12.1, "tap"); ev(12.5, "swipe", -0.3); ev(12.95, "click", -0.2); ev(13.3, "swipe", 0.3); ev(13.75, "click", 0.2)
ev(14.3, "pop", -0.2); ev(14.5, "thump")
ev(16.1, "tap"); ev(16.3, "pop", -0.2); ev(16.45, "pop", 0.2); ev(16.5, "shimmer")
ev(16.9, "rustle"); ev(17.9, "rustle"); ev(17.85, "stamp"); ev(18.2, "thump"); ev(18.4, "tap"); ev(18.6, "tap", 0.2)
ev(20.1, "tap"); ev(20.25, "tap", 0.2); ev(20.5, "click"); ev(21.2, "pop", -0.2); ev(21.45, "thump"); ev(21.9, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
