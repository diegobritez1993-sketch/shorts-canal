"""Short 2026-12-21 15:00 — Mente y emociones: ¿nervios? No te digas "calmate", decite "esto me entusiasma".

Fuente: Alison Wood Brooks (Harvard Business School), "Get Excited", J. of Experimental Psychology: General;
comunicado de la APA, 23/12/2013: karaoke con 113 personas, puntaje promedio 80% (dijeron estar entusiasmadas),
69% (calma, enojo o tristeza) y 53% (dijeron estar ansiosas). Discurso con 140 personas: los de "entusiasmo"
hablaron más y fueron evaluados como más convincentes, competentes y relajados que los de "calma".
"""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine import *

FUENTE = "Alison Wood Brooks, Harvard · APA, 2013"


def beat(t, bpm=130):
    """Latido 0..1 (golpe corto y decae)."""
    ph = (t * bpm / 60) % 1.0
    return math.exp(-ph * 6)


def ecg(d, y, t, col, x0=0, x1=1080, amp=110, period=300, speed=520, width=10):
    pts = []
    for x in range(int(x0), int(x1) + 1, 6):
        u = ((x + t * speed) % period) / period
        v = 0
        if 0.40 < u < 0.46: v = -(u - 0.40) / 0.06
        elif 0.46 <= u < 0.54: v = -1 + (u - 0.46) / 0.08 * 1.55
        elif 0.54 <= u < 0.60: v = 0.55 * (1 - (u - 0.54) / 0.06)
        pts.append((S(x), S(y + v * amp)))
    d.line(pts, fill=col, width=S(width), joint="curve")


def mic(d, cx, cy, s, col=C, head=Y):
    """Micrófono de mano, vertical."""
    d.polygon([(S(cx - s * 0.13), S(cy)), (S(cx + s * 0.13), S(cy)), (S(cx + s * 0.07), S(cy + s * 0.75)), (S(cx - s * 0.07), S(cy + s * 0.75))], fill=col)
    circle(d, cx, cy - s * 0.1, s * 0.24, fill=head)
    for k in (-1, 0, 1):
        d.line([S(cx - s * 0.2), S(cy - s * 0.1 + k * s * 0.09), S(cx + s * 0.2), S(cy - s * 0.1 + k * s * 0.09)], fill=K, width=S(5))
    rrect(d, cx - s * 0.17, cy + s * 0.08, cx + s * 0.17, cy + s * 0.15, 8, fill=G)


def note(d, cx, cy, s, col):
    circle(d, cx, cy, s * 0.22, fill=col)
    d.line([S(cx + s * 0.18), S(cy), S(cx + s * 0.18), S(cy - s * 0.75)], fill=col, width=S(8))
    d.line([S(cx + s * 0.18), S(cy - s * 0.75), S(cx + s * 0.48), S(cy - s * 0.55)], fill=col, width=S(12))


def globo(d, lt, t0, cx, cy, w, h, txt, fill, ink, size, side=1):
    """Globo de diálogo con texto."""
    e = back(prog(lt, t0, 0.35))
    if e <= 0.02: return
    rrect(d, cx - w / 2 * e, cy - h / 2 * e, cx + w / 2 * e, cy + h / 2 * e, 40 * e, fill=fill)
    bx = cx + side * w * 0.28 * e
    d.polygon([(S(bx - 34 * e), S(cy + h / 2 * e - 4)), (S(bx + 34 * e), S(cy + h / 2 * e - 4)), (S(bx + side * 40 * e), S(cy + h / 2 * e + 50 * e))], fill=fill)
    text_c(d, cx, cy - 4, txt, "A", size, ink, scale=e, bg=fill)


def check(d, cx, cy, s, p, col=GREEN):
    if p <= 0: return
    a, b, c = (cx - s * 0.5, cy), (cx - s * 0.1, cy + s * 0.38), (cx + s * 0.55, cy - s * 0.42)
    q = ease_out(p)
    pts = [a, (lerp(a[0], b[0], min(1, q / .4)), lerp(a[1], b[1], min(1, q / .4)))]
    if q > 0.4:
        r = (q - .4) / .6
        pts.append((lerp(b[0], c[0], r), lerp(b[1], c[1], r)))
    d.line([(S(x), S(y)) for x, y in pts], fill=col, width=int(S(s * 0.2)), joint="curve")


def b1(d, t):
    ecg(d, 800, t, mix(K, R, 0.75))
    heart(d, 540, 800, 400 + 60 * beat(t), R)
    pop_line(d, t, -0.2, 540, 360, "¿NERVIOS?", 230, Y)
    pop_line(d, t, 0.7, 540, 1160, "NO TE DIGAS", 130, C)
    pop_line(d, t, 1.1, 540, 1330, "\"CALMATE\"", 190, C)
    p = ease_out(prog(t, 1.9, 0.3))
    if p > 0:
        d.line([S(230), S(1350), S(lerp(230, 850, p)), S(lerp(1350, 1310, p))], fill=R, width=S(26))
    slide_line(d, t, 2.4, 540, 1500, "hay una frase que funciona mejor", 50, C, kind="SemiBold", dy=25)


def b2(d, t):
    lt = t - 4
    slide_line(d, lt, 0.1, 540, 290, "113 PERSONAS", 150, Y)
    slide_line(d, lt, 0.3, 540, 430, "TUVIERON QUE CANTAR", 110, C)
    e = back(prog(lt, 0.4, 0.4))
    if e > 0.02:
        mic(d, 540, 700 + 8 * math.sin(lt * 5), 330 * e)
        for k in range(4):
            q = (lt * 0.5 + k / 4) % 1
            sd = -1 if k % 2 else 1
            note(d, 540 + sd * (170 + q * 210), 860 - q * 260 + 20 * math.sin(q * 9), 90 * e, mix(K, Y if k < 2 else C, math.sin(math.pi * q)))
    slide_line(d, lt, 1.0, 540, 1050, "antes, cada grupo decía una frase:", 48, C, kind="SemiBold", dy=25)
    globo(d, lt, 1.4, 380, 1190, 600, 150, "ESTOY NERVIOSO", R, C, 84, side=-1)
    globo(d, lt, 2.1, 660, 1410, 720, 150, "ESTOY ENTUSIASMADO", Y, K, 84, side=1)


def b3(d, t):
    lt = t - 8
    slide_line(d, lt, 0.1, 540, 270, "¿QUIÉN CANTÓ", 120, C)
    slide_line(d, lt, 0.25, 540, 405, "MEJOR?", 130, C)
    base = 1240
    data = [(215, 53, R, "nervioso", 0.5), (540, 69, G, "calma, enojo", 1.1), (865, 80, Y, "entusiasmado", 1.8)]
    for cx, v, col, lab, t0 in data:
        p = ease_out(prog(lt, t0, 0.6))
        if p <= 0: continue
        h = 700 * v / 80 * p
        rrect(d, cx - 125, base - h, cx + 125, base, 24, fill=col)
        text_c(d, cx, base - h + 85, f"{int(round(v * p))}", "A", 130, K if col != R else C, bg=col)
        text_c(d, cx, base + 50, lab, "Bold", 40, C, alpha=p)
        if v == 69: text_c(d, cx, base + 98, "o tristeza", "Bold", 40, C, alpha=p)
    pop_line(d, lt, 2.6, 540, 1430, "UNA SOLA FRASE", 120, Y)
    slide_line(d, lt, 2.8, 540, 1530, "puntaje promedio sobre 100 en el karaoke", 40, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 2.9, 540, 1590, FUENTE, 34, G, kind="SemiBold", dy=20)


def b4(d, t):
    lt = t - 12
    slide_line(d, lt, 0.1, 540, 290, "Y HABLANDO EN", 120, C)
    pop_line(d, lt, 0.25, 540, 430, "PÚBLICO, IGUAL", 140, Y)
    slide_line(d, lt, 0.5, 540, 550, "los del \"entusiasmo\" fueron vistos como...", 44, C, kind="SemiBold", dy=25)
    for k, w in enumerate(("MÁS CONVINCENTES", "MÁS CAPACES", "MÁS RELAJADOS")):
        t0 = 0.8 + k * 0.6
        p = ease_out(prog(lt, t0, 0.3))
        if p <= 0: continue
        x = lerp(-900, 110, p); y = 650 + k * 210
        rrect(d, x, y, x + 860, y + 170, 40, fill=K2)
        circle(d, x + 110, y + 85, 56, fill=mix(K2, GREEN, 0.25))
        check(d, x + 106, y + 85, 70, prog(lt, t0 + 0.25, 0.3))
        text_l(d, x + 210, y + 80, w, "A", 80, C)
    pop_line(d, lt, 2.7, 540, 1390, "¡SÍ, MÁS RELAJADOS!", 100, Y)
    slide_line(d, lt, 2.9, 540, 1490, "que los que se decían \"estoy tranquilo\"", 42, C, kind="SemiBold", dy=20)
    slide_line(d, lt, 3.0, 540, 1555, "140 personas · " + FUENTE, 32, G, kind="SemiBold", dy=20)


def b5(d, t):
    lt = t - 16
    slide_line(d, lt, 0.1, 540, 280, "¿POR QUÉ?", 150, C)
    slide_line(d, lt, 0.3, 540, 410, "tu cuerpo ya está acelerado", 50, C, kind="SemiBold", dy=25)
    e = back(prog(lt, 0.3, 0.4))
    cx, cy, r = 540, 920, 340 * e
    if e > 0.02:
        for a0, a1, col in ((180, 238, GREEN), (242, 298, (90, 90, 90)), (302, 360, R)):
            d.arc([S(cx - r), S(cy - r), S(cx + r), S(cy + r)], a0, a1, fill=col, width=S(70))
        # 1º intenta bajar a calma y rebota; después queda arriba, en amarillo
        up = 340 + 6 * math.sin(lt * 40)
        q = prog(lt, 0.9, 0.9)
        ang = up - 55 * math.sin(math.pi * q)
        a = math.radians(ang)
        d.line([S(cx), S(cy), S(cx + math.cos(a) * r * 0.74), S(cy + math.sin(a) * r * 0.74)], fill=C, width=S(18))
        circle(d, cx, cy, 34, fill=C)
        text_c(d, 235, 985, "calma", "Bold", 44, GREEN)
        text_c(d, 845, 985, "a mil", "Bold", 44, R)
    pop_line(d, lt, 1.0, 540, 1110, "FRENAR DE GOLPE CUESTA", 98, C)
    pop_line(d, lt, 2.0, 540, 1260, "NERVIOS → ENTUSIASMO", 112, Y)
    pill(d, lt, 2.5, 540, 1400, 760, "ES LA MISMA ENERGÍA", fill=Y, ink=K, size=48, h=110)


def b6(d, t):
    lt = t - 20
    slide_line(d, lt, 0.05, 540, 290, "ANTES DEL EXAMEN,", 104, C)
    slide_line(d, lt, 0.2, 540, 415, "LA ENTREVISTA O LA CITA", 104, C)
    slide_line(d, lt, 0.5, 540, 540, "decite en voz alta:", 52, C, kind="SemiBold", dy=25)
    globo(d, lt, 0.8, 540, 730, 900, 220, "¡ESTO ME ENTUSIASMA!", Y, K, 98, side=-1)
    e = back(prog(lt, 0.6, 0.4))
    if e > 0.02:
        person(d, 260, 1080, 320 * e, C)
        heart(d, 260, 1190, 70 + 14 * beat(lt), R)
    pop_line(d, lt, 1.5, 700, 1010, "¿Y A VOS QUÉ", 100, C)
    pop_line(d, lt, 1.65, 700, 1135, "TE PONE", 100, C)
    pop_line(d, lt, 1.8, 700, 1260, "NERVIOSO?", 120, Y)
    slide_line(d, lt, 2.1, 540, 1430, "contalo en los comentarios", 50, C, kind="SemiBold", dy=25)


BEATS_EP = [(0, 4, b1), (4, 8, b2), (8, 12, b3), (12, 16, b4), (16, 20, b5), (20, 23.2, b6), (23.2, 25.01, outro)]

standard_sounds(BEATS_EP)
ev(0.0, "thump")
for k in range(1, 8):
    ev(k * 60 / 130, "thump" if k < 4 else "click", 0)
ev(0.7, "pop", -0.2); ev(1.1, "pop", 0.2); ev(1.9, "swipe"); ev(2.05, "stamp"); ev(2.4, "tap")
ev(4.1, "pop", -0.3); ev(4.3, "tap", 0.3); ev(4.4, "shimmer"); ev(5.0, "tap"); ev(5.4, "pop", -0.4); ev(6.1, "pop", 0.4); ev(6.2, "ding")
ev(8.1, "tap", -0.2); ev(8.25, "tap", 0.2)
for t0 in (8.5, 9.1, 9.8):
    for k in range(5): ev(t0 + k * 0.1, "tick", 0.3 if k % 2 else -0.3)
ev(9.0, "tap", -0.4); ev(9.6, "tap"); ev(10.35, "thump"); ev(10.4, "ding", 0.3); ev(10.6, "pop"); ev(10.85, "tap")
ev(12.1, "tap", -0.2); ev(12.25, "pop", 0.2); ev(12.5, "tap")
for k in range(3): ev(12.75 + k * 0.6, "swipe", -0.4); ev(13.1 + k * 0.6, "click", 0.3)
ev(14.7, "thump"); ev(14.9, "tap")
ev(16.1, "tap"); ev(16.3, "tap", 0.2); ev(16.5, "buzz"); ev(17.0, "pop"); ev(17.7, "buzz"); ev(18.0, "thump"); ev(18.5, "pop"); ev(18.6, "shimmer")
ev(20.05, "tap", -0.2); ev(20.2, "tap", 0.2); ev(20.5, "tap"); ev(20.8, "pop"); ev(20.9, "ding"); ev(21.5, "pop", 0.2); ev(21.65, "pop", 0.3); ev(21.8, "thump"); ev(22.1, "tap")

if __name__ == "__main__":
    main(BEATS_EP)
