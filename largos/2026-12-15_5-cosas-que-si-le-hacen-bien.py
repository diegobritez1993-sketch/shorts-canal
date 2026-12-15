"""Video largo #8: 5 cosas que SÍ le hacen bien a tu hijo (y no son pantallas). 3:00, 16:9.
Pilar: Chicos y pantallas. Profundiza Shorts #85, #61, #53, #77, #81 con ángulo nuevo: "lo que sí funciona"
(el largo #4 era "errores de los adultos").
Datos re-verificados el 15/12/2026:
 1 Cuento diario: Logan, Justice, Yumuş y Chaparro-Moreno, J. Dev. Behav. Pediatrics 2019 (Ohio State News):
   60 libros (30 de cartón + 30 ilustrados de los 100 más prestados); cartón ~140 palabras, ilustrado ~228;
   hasta los 5 años: nunca 4.662; 1-2/sem 63.570; diario 296.660; 5 por día 1.483.300.
 2 Recreo afuera: Wu et al., Ophthalmology 2013 (PubMed 23462271): 571 chicos de 7-11 años, 2 escuelas del sur de
   Taiwán (333 programa / 238 control), 1 año; miopía nueva 8,41% vs 17,65%.
 3 Sin pantallas: Uhls, Greenfield et al., Computers in Human Behavior 2014 (UCLA Health): 51 de 6.º grado, 5 días
   de campamento sin aparatos vs 54 de la misma escuela; 48 fotos de caras; errores 14,02 → 9,41; control mejoró
   significativamente menos; ~4,5 h de pantalla por día de escuela.
 4 Videollamada: Myers, LeWitt, Gallo y Maselli, Developmental Science 2016 (ScienceDaily 18/07/2016): 60 chicos
   de 1 a 2 años, 1 semana, en vivo (FaceTime) vs video grabado; solo en vivo aprendieron palabras/patrones y
   reconocieron y prefirieron a la persona; desde ~17 meses le sacan provecho.
 5 Moverse: OMS 22/11/2019 + Guthold et al., Lancet Child & Adolescent Health 2019: 60 min/día moderada o intensa
   (5-17); ~1,6 millones de alumnos de 11-17, 146 países; >80% insuficiente; chicas 85%, varones 78%;
   beneficios: corazón y pulmones, músculos, huesos, desarrollo cognitivo y socializar.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine_largo import *
import engine_largo as EL

DUR_TOTAL = 180.0
BLUE = (90, 170, 255)
GRIS = (60, 60, 60)
SKIN = (235, 200, 160)
def SI(v): return int(round(S(v)))

# ---------- íconos propios ----------
def kid(d, cx, cy, s, col):
    circle(d, cx, cy - s * 0.22, s * 0.22, fill=col)
    d.pieslice([S(cx - s * 0.3), S(cy + s * 0.02), S(cx + s * 0.3), S(cy + s * 0.6)], 180, 360, fill=col)

def runner(d, cx, cy, s, col, t):
    """Chico corriendo: cabeza, tronco y piernas/brazos que se balancean."""
    a = math.sin(t * 10) * 0.7
    circle(d, cx, cy - s * 0.55, s * 0.16, fill=col)
    hip = (cx, cy + s * 0.05); sh = (cx + s * 0.05, cy - s * 0.35)
    d.line([S(sh[0]), S(sh[1]), S(hip[0]), S(hip[1])], fill=col, width=SI(s * 0.12))
    for sg in (1, -1):
        ang = a * sg
        d.line([S(hip[0]), S(hip[1]), S(hip[0] + math.sin(ang) * s * 0.45), S(hip[1] + math.cos(ang) * s * 0.45)], fill=col, width=SI(s * 0.1))
        d.line([S(sh[0]), S(sh[1]), S(sh[0] - math.sin(ang) * s * 0.35), S(sh[1] + math.cos(ang) * s * 0.3)], fill=col, width=SI(s * 0.08))

def book(d, cx, cy, w, h, flip):
    """Libro abierto; flip 0..1 = una hoja dando vuelta."""
    rrect(d, cx - w / 2 - 14, cy - h / 2 + 14, cx + w / 2 + 14, cy + h / 2 + 22, 14, fill=(150, 60, 50))
    d.polygon([(S(cx - w / 2), S(cy - h / 2)), (S(cx), S(cy - h / 2 + 20)), (S(cx), S(cy + h / 2 + 4)), (S(cx - w / 2), S(cy + h / 2 - 10))], fill=C)
    d.polygon([(S(cx + w / 2), S(cy - h / 2)), (S(cx), S(cy - h / 2 + 20)), (S(cx), S(cy + h / 2 + 4)), (S(cx + w / 2), S(cy + h / 2 - 10))], fill=mix(C, K, 0.08))
    for k in range(5):
        yy = cy - h / 2 + 60 + k * (h - 110) / 4
        d.line([S(cx - w / 2 + 30), S(yy), S(cx - 30), S(yy + 8)], fill=GRIS, width=SI(6))
        d.line([S(cx + 30), S(yy + 8), S(cx + w / 2 - 30), S(yy)], fill=GRIS, width=SI(6))
    if 0 < flip < 1:
        xe = cx + (w / 2) * math.cos(flip * math.pi)
        lift = math.sin(flip * math.pi) * 60
        d.polygon([(S(cx), S(cy - h / 2 + 20)), (S(xe), S(cy - h / 2 - lift)), (S(xe), S(cy + h / 2 - 10 - lift)), (S(cx), S(cy + h / 2 + 4))], fill=mix(C, Y, 0.25))
    d.line([S(cx), S(cy - h / 2 + 20), S(cx), S(cy + h / 2 + 4)], fill=GRIS, width=SI(4))

def face(d, cx, cy, r, mood):
    circle(d, cx, cy, r, fill=SKIN)
    ey = cy - r * 0.15
    for sx in (-1, 1):
        circle(d, cx + sx * r * 0.35, ey, r * 0.1, fill=K)
    mw = r * 0.5
    if mood == "feliz":
        d.arc([S(cx - mw), S(cy - r * 0.1), S(cx + mw), S(cy + r * 0.6)], 20, 160, fill=K, width=SI(r * 0.1))
    elif mood == "triste":
        d.arc([S(cx - mw), S(cy + r * 0.3), S(cx + mw), S(cy + r * 0.9)], 200, 340, fill=K, width=SI(r * 0.1))
        circle(d, cx + r * 0.4, ey + r * 0.3, r * 0.08, fill=BLUE)
    elif mood == "enojo":
        for sx in (-1, 1):
            d.line([S(cx + sx * r * 0.55), S(ey - r * 0.3), S(cx + sx * r * 0.15), S(ey - r * 0.12)], fill=K, width=SI(r * 0.09))
        d.line([S(cx - mw * 0.7), S(cy + r * 0.45), S(cx + mw * 0.7), S(cy + r * 0.45)], fill=K, width=SI(r * 0.1))
    else:  # miedo
        circle(d, cx, cy + r * 0.45, r * 0.2, fill=K)

def tent(d, cx, cy, s):
    d.polygon([(S(cx), S(cy - s * 0.6)), (S(cx - s * 0.7), S(cy + s * 0.4)), (S(cx + s * 0.7), S(cy + s * 0.4))], fill=(60, 140, 90))
    d.polygon([(S(cx), S(cy - s * 0.2)), (S(cx - s * 0.18), S(cy + s * 0.4)), (S(cx + s * 0.18), S(cy + s * 0.4))], fill=K)

def fire(d, cx, cy, s, t):
    for k, ang in enumerate((-0.4, 0.4)):
        d.line([S(cx - math.cos(ang) * s * 0.5), S(cy + s * 0.1 + math.sin(ang) * s * 0.2),
                S(cx + math.cos(ang) * s * 0.5), S(cy + s * 0.1 - math.sin(ang) * s * 0.2)], fill=(110, 80, 50), width=SI(s * 0.14))
    for k, col in enumerate((R, (255, 140, 30), Y)):
        sc = 1 - k * 0.28
        fl = 1 + 0.12 * math.sin(t * 13 + k * 2)
        hgt = s * 0.9 * sc * fl
        d.polygon([(S(cx - s * 0.32 * sc), S(cy)), (S(cx + math.sin(t * 7 + k) * s * 0.08), S(cy - hgt)), (S(cx + s * 0.32 * sc), S(cy))], fill=col)

def screen_call(d, cx, cy, w, h, t, live=True):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 22, fill=K2, outline=C, width=8)
    rrect(d, cx - w / 2 + 18, cy - h / 2 + 18, cx + w / 2 - 18, cy + h / 2 - 18, 12, fill=(40, 60, 90))
    person(d, cx, cy + h * 0.12, h * 0.6, mix(C, Y, 0.15))
    # mano que saluda
    a = math.sin(t * 6) * 0.5
    hx, hy = cx + h * 0.22, cy - h * 0.02
    d.line([S(hx), S(hy + 30), S(hx + math.sin(a) * 60), S(hy - 50)], fill=mix(C, Y, 0.15), width=SI(18))
    if live:
        circle(d, cx - w / 2 + 50, cy - h / 2 + 50, 12, fill=R if (t % 1.0) < 0.6 else K2)
        text_l(d, cx - w / 2 + 72, cy - h / 2 + 50, "EN VIVO", "A", 30, C)
    else:
        text_l(d, cx - w / 2 + 40, cy - h / 2 + 50, "GRABADO", "A", 30, G)

def check(d, cx, cy, s, col=GREEN):
    d.line([S(cx - s * 0.5), S(cy), S(cx - s * 0.15), S(cy + s * 0.35), S(cx + s * 0.55), S(cy - s * 0.4)], fill=col, width=SI(s * 0.18), joint="curve")

def cross(d, cx, cy, s, col=R):
    for sg in (1, -1):
        d.line([S(cx - s * 0.45), S(cy - sg * s * 0.45), S(cx + s * 0.45), S(cy + sg * s * 0.45)], fill=col, width=SI(s * 0.18))

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.4))
        if e > 0.02:
            kid(d, 820, 250, 240 * e, C)
            phone(d, 1060, 230, 110 * e, 200 * e, t=t)
            if t > 1.4:
                ban(d, 1060, 230, 140, ease_out(prog(t, 1.4, 0.4)), width=18)
        pop_fit(d, t, 0.3, 960, 540, "¿Y SI EN VEZ DE LA PANTALLA...?", 120, C, 1750)
        slide_fit(d, t, 0.8, 960, 670, "no todo es prohibir: hay cosas que suman, y mucho", 52, C, 1500)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 600 * sc + sx, 860 - 80 * sc + sy, 960 + 600 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=GREEN)
            text_c(d, 960 + sx, 857 + sy, "LO QUE SÍ LE HACE BIEN", "A", 110, K, scale=sc, bg=GREEN)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 COSAS QUE SÍ LE HACEN BIEN", 120, C, 1700)
        pop_fit(d, lt, 0.35, 960, 510, "A TU HIJO (Y NO SON PANTALLAS)", 110, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                circle(d, cx, 720, 62 * p, fill=K2, outline=GREEN, width=6)
                text_c(d, cx, 718, str(k + 1), "A", 70, Y, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 880, "cada una con su estudio · y la n.º 4 sí usa una pantalla", 44, C, 1600)

# ---------- visuales ----------
def vis_book(d, lt, cx, cy):
    """Libro que da vuelta hojas + contador de palabras; después barras nunca / a diario / 5 por día. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        book(d, cx, cy - 120, 520, 300, (c % 1.25) / 1.25)
        n = 296660 * ease_out(prog(c, 0.3, 4.0))
        text_c(d, cx, cy + 150, fmt_num(n), "A", 110, Y)
        text_c(d, cx, cy + 250, "PALABRAS", "A", 50, C)
        text_c(d, cx, cy + 340, "un cuento por día, hasta los 5 años", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        data = [("NUNCA", 4662, R), ("1-2 x SEMANA", 63570, C), ("A DIARIO", 296660, Y)]
        base = cy + 200
        for k, (lab, v, col) in enumerate(data):
            x = cx - 250 + k * 250
            f = ease_out(prog(cc, 0.2 + k * 0.5, 1.0))
            hh = max(6, 460 * v / 296660 * f)
            rrect(d, x - 85, base - hh, x + 85, base, 12, fill=col)
            if f > 0.05:
                text_c(d, x, base - hh - 45, fmt_num(v * f), "A", 48, col)
            text_c(d, x, base + 50, lab, "A", 38, C)
        d.line([S(cx - 370), S(base), S(cx + 370), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 340, "palabras escuchadas antes de los 5", "SemiBold", 40, G)

def vis_sun(d, lt, cx, cy):
    """Patio con sol y chicos corriendo; después dos donas: recreo afuera vs escuela común. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        sun(d, cx + 230, cy - 270, 70, lt)
        d.line([S(cx - 420), S(cy + 180), S(cx + 420), S(cy + 180)], fill=GREEN, width=SI(14))
        for k in range(3):
            x = cx - 400 + ((lt * 160 + k * 280) % 800)
            runner(d, x, cy + 60, 190, [C, Y, BLUE][k], lt + k)
        # arco con la pelota
        bx = cx - 200 + 400 * ((lt * 0.4) % 1.0)
        by = cy - 40 - abs(math.sin(lt * 4)) * 160
        circle(d, bx, by, 26, fill=R)
        text_c(d, cx - 170, cy - 280, "RECREO AFUERA", "A", 56, Y)
        text_c(d, cx, cy + 300, "571 chicos · 1 año · Taiwán", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        f1 = 0.0841 * ease_out(prog(cc, 0.2, 1.2))
        f2 = 0.1765 * ease_out(prog(cc, 1.2, 1.2))
        donut(d, cx - 200, cy - 60, 170, f1, f"{f1 * 100:.1f}%".replace(".", ","), GREEN)
        donut(d, cx + 200, cy - 60, 170, f2, f"{f2 * 100:.1f}%".replace(".", ","), R)
        text_c(d, cx - 200, cy + 160, "RECREO AFUERA", "A", 42, C)
        text_c(d, cx + 200, cy + 160, "ESCUELA COMÚN", "A", 42, C)
        text_c(d, cx, cy + 300, "chicos que empezaron con miopía en 1 año", "SemiBold", 38, G)

def vis_camp(d, lt, cx, cy):
    """Campamento con fogata y el celu tachado; después caras para adivinar y errores que bajan. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        rnd = random.Random(5)
        for k in range(16):
            x, y = cx + rnd.uniform(-400, 400), cy + rnd.uniform(-380, -180)
            tw = 0.5 + 0.5 * math.sin(lt * rnd.uniform(1.5, 4) + k)
            circle(d, x, y, rnd.uniform(2, 5), fill=mix(K, C, 0.5 * tw))
        tent(d, cx - 200, cy + 40, 330)
        fire(d, cx + 150, cy + 150, 140, lt)
        for k in range(2):
            kid(d, cx + 30 + k * 250, cy + 110, 150, mix(C, Y, 0.3 * k))
        phone(d, cx + 280, cy - 200, 80, 140, t=lt)
        ban(d, cx + 280, cy - 200, 105, ease_out(prog(c, 0.6, 0.4)), width=14)
        text_c(d, cx, cy + 340, "5 días sin celu, tele ni compu", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        moods = ["feliz", "triste", "enojo", "miedo"]
        for k, m in enumerate(moods):
            p = back(prog(cc, 0.1 + k * 0.2, 0.3))
            if p > 0.02:
                face(d, cx - 300 + k * 200, cy - 220, 75 * p, m)
        text_c(d, cx, cy - 100, "¿QUÉ SIENTE?", "A", 50, C)
        f = ease_out(prog(cc, 1.5, 1.8))
        v = lerp(14.02, 9.41, f)
        w = 600 * v / 14.02
        rrect(d, cx - 300, cy + 20, cx + 300, cy + 100, 20, fill=GRIS)
        rrect(d, cx - 300, cy + 20, cx - 300 + w, cy + 100, 20, fill=lerp_col(R, GREEN, f))
        text_c(d, cx, cy + 180, f"{v:.0f} ERRORES".replace(".", ","), "A", 80, lerp_col(R, GREEN, f))
        text_c(d, cx, cy + 300, "promedio, de 48 fotos de caras", "SemiBold", 40, G)

def lerp_col(a, b, p): return mix(a, b, clamp(p))

def vis_call(d, lt, cx, cy):
    """Tablet con videollamada en vivo y bebé que aplaude al mismo tiempo; después en vivo ✓ vs grabado ✗. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        screen_call(d, cx + 120, cy - 120, 460, 320, lt, live=True)
        clap = abs(math.sin(lt * 5))
        bx, by = cx - 270, cy + 140
        kid(d, bx, by, 220, C)
        for sg in (1, -1):
            hx = bx + sg * (20 + 50 * clap)
            circle(d, hx, by + 20, 22, fill=C)
        if clap < 0.2:
            for k in range(3):
                a = -math.pi / 2 + (k - 1) * 0.6
                d.line([S(bx + math.cos(a) * 50), S(by - 20 + math.sin(a) * 50), S(bx + math.cos(a) * 85), S(by - 20 + math.sin(a) * 85)], fill=Y, width=SI(8))
        text_c(d, cx + 120, cy + 120, "TE VE Y TE CONTESTA", "A", 50, Y)
        text_c(d, cx, cy + 330, "aplauden juntos, como en persona", "SemiBold", 40, G)
    else:
        cc = c - 5.5
        for k, live in enumerate((True, False)):
            x = cx - 210 + k * 420
            p = back(prog(cc, 0.1 + k * 0.4, 0.3))
            if p < 0.02: continue
            screen_call(d, x, cy - 120, 340 * p + 1, 240 * p + 1, lt, live=live)
            q = back(prog(cc, 1.4 + k * 0.5, 0.3))
            if q > 0.02:
                (check if live else cross)(d, x, cy + 110, 120 * q)
                text_c(d, x, cy + 230, "APRENDIÓ" if live else "NO APRENDIÓ", "A", 46, GREEN if live else R)
        text_c(d, cx, cy + 330, "la misma persona, la misma semana", "SemiBold", 40, G)

def vis_move(d, lt, cx, cy):
    """Reloj que llena 60 min con un chico corriendo; después 10 siluetas: 8 no llegan. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        f = ease_out(prog(c, 0.2, 3.8))
        clock(d, cx - 190, cy - 100, 190, f, turns=1, fill_deg=360)
        text_c(d, cx - 190, cy + 150, f"{int(round(60 * f))} MIN", "A", 80, Y)
        runner(d, cx + 230, cy - 60, 300, C, lt)
        bx = cx + 230 + math.sin(lt * 5) * 90
        circle(d, bx, cy + 140 - abs(math.sin(lt * 5)) * 120, 34, fill=R)
        text_c(d, cx, cy + 320, "por día, de 5 a 17 años (OMS)", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        for k in range(10):
            x = cx - 360 + (k % 5) * 180
            y = cy - 220 + (k // 5) * 260
            p = back(prog(cc, 0.1 + k * 0.08, 0.3))
            if p < 0.02: continue
            on = k >= 8
            col = GREEN if on else GRIS
            if cc > 1.4 and not on:
                col = mix(GRIS, R, ease_out(prog(cc, 1.4, 0.5)) * 0.7)
            kid(d, x, y, 180 * p, col)
        if cc > 1.4:
            pop_fit(d, cc, 1.4, cx, cy + 260, "+80% NO LLEGA", 80, R, 800)
        text_c(d, cx, cy + 350, "1,6 millones de alumnos de 11 a 17", "SemiBold", 38, G)

# ---------- capítulos ----------
CH = [
    (1, "UN CUENTO POR DÍA", vis_book, "Logan y otros, Ohio State, J. Dev. Behav. Pediatrics (2019)", [
        ("¿LE LEÉS UN CUENTO?", "parece poco, pero se acumula como un ahorro"),
        ("CONTARON LAS PALABRAS", "de 60 libros infantiles de los más prestados"),
        ("UNAS 228 POR LIBRO", "en los ilustrados; en los de cartón, unas 140"),
        ("A DIARIO: CASI 300.000", "palabras escuchadas antes de cumplir 5 años"),
        ("SIN CUENTOS: 4.662", "si nunca le leen, en esos mismos 5 años"),
        ("AYUDA A APRENDER A LEER", "las palabras de los libros pesan, dicen ellos"),
        ("EL TRUCO PARA HOY", "un cuento antes de dormir, aunque sea el mismo"),
    ]),
    (2, "JUGAR AL AIRE LIBRE", vis_sun, "Wu y otros, Ophthalmology (2013)", [
        ("¿CUÁNTO JUEGA AFUERA?", "el aire libre también cuida los ojos"),
        ("571 CHICOS EN TAIWÁN", "de 7 a 11 años, en dos escuelas cercanas"),
        ("RECREO AL AIRE LIBRE", "en una, los mandaban afuera en cada recreo"),
        ("LA OTRA, COMO SIEMPRE", "sin cambiar nada, para poder comparar"),
        ("UN AÑO DESPUÉS", "contaron cuántos empezaron con miopía"),
        ("8,4% CONTRA 17,6%", "con recreo afuera, menos de la mitad"),
        ("EL TRUCO PARA HOY", "recreo y tardes afuera: plaza, patio, vereda"),
    ]),
    (3, "UNOS DÍAS SIN PANTALLAS", vis_camp, "Uhls, Greenfield y otros, UCLA, Computers in Human Behavior (2014)", [
        ("¿SABE LEER UNA CARA?", "alegría, tristeza, enojo, miedo... sin emojis"),
        ("51 CHICOS DE SEXTO GRADO", "5 días de campamento sin celu, tele ni compu"),
        ("54 SE QUEDARON IGUAL", "misma escuela, con sus pantallas de siempre"),
        ("48 FOTOS DE CARAS", "antes y después: ¿qué siente esta persona?"),
        ("ERRORES: DE 14 A 9", "en el campamento; los otros mejoraron menos"),
        ("USABAN 4,5 H DE PANTALLA", "por día de escuela (estudio chico, ojo)"),
        ("EL TRUCO PARA HOY", "un día sin pantallas: salida, juego y charla"),
    ]),
    (4, "VIDEOLLAMADA CON LA ABUELA", vis_call, "Myers y otros, Lafayette College, Developmental Science (2016)", [
        ("¿ESTA PANTALLA CUENTA?", "hablar en vivo con la abuela o el tío"),
        ("60 CHICOS DE 1 Y 2 AÑOS", "una semana aprendiendo de alguien nuevo"),
        ("MITAD: EN VIVO", "por videollamada, con alguien que contesta"),
        ("MITAD: VIDEO GRABADO", "la misma persona, pero sin poder contestar"),
        ("SOLO EN VIVO APRENDIERON", "palabras nuevas, y después la reconocían"),
        ("DESDE LOS 17 MESES", "ya le sacan provecho, según los autores"),
        ("EL TRUCO PARA HOY", "videollamada con la familia: canten y jueguen"),
    ]),
    (5, "MOVERSE UNA HORA", vis_move, "OMS (22/11/2019) · Guthold y otros, Lancet Child & Adolescent Health (2019)", [
        ("60 MINUTOS POR DÍA", "lo que recomienda la OMS de 5 a 17 años"),
        ("QUE LO AGITE UN POCO", "actividad moderada o intensa, no solo pasear"),
        ("1,6 MILLONES DE ALUMNOS", "de 11 a 17 años, en 146 países"),
        ("4 DE CADA 5 NO LLEGAN", "más del 80% no se mueve lo suficiente"),
        ("CHICAS 85% · VARONES 78%", "no llegan; las chicas, todavía menos activas"),
        ("HUESOS, CORAZÓN, CABEZA", "también ayuda a pensar y a hacer amigos"),
        ("EL TRUCO PARA HOY", "todo suma: caminar, bici, pelota, bailar"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_si(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'cosa n de 5' en verde."""
    _t0, _t1, base = chapter(n, title, beats, vis, src, t0, dur)
    def fn(d, t):
        lt = t - t0
        if lt < 3.0:
            sx, sy = shake(lt, 0.25, 0.35, 18)
            p = prog(lt, 0.0, 0.22)
            if p > 0:
                sc = lerp(2.2, 1.0, ease_out(p))
                text_c(d, 960 + sx, 420 + sy, f"#{n}", "A", 300, Y, scale=sc)
            pop_fit(d, lt, 0.45, 960, 700, title, 130, C, 1700)
            slide_fit(d, lt, 0.8, 960, 820, f"cosa {n} de 5 que sí suma", 44, GREEN, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LAS 5 QUE SÍ SUMAN", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL YA HACÉS EN CASA?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios: ¿1, 2... o las 5?", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a alguien que tenga chicos en casa", 40, G, 1500)
    else:
        l3 = lt - 6.0
        e = back(prog(l3, 0, 0.35))
        if e > 0.02: warning(d, 960, 330, 260 * e)
        pop_fit(d, l3, 0.2, 960, 640, "NO DIGAS QUE NO TE AVISÉ", 140, Y, 1700)

SCENES_EP = [(0, CH_T0, intro)]
for k, (n, title, vis, src, beats) in enumerate(CH):
    SCENES_EP.append(chapter_si(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.0, "pop"); ev(0.3, "pop", -0.3); ev(0.8, "tap"); ev(1.4, "thump"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def vend(k): return CH_T0 + k * CH_DUR + CH_DUR
# 1 libro: hojas (rustle) + contador (tick) + barras
v = CH_T0 + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(0):
        for k in range(4): ev(tb + k * 1.25 + 0.3, "rustle", 0.3)
        for k in range(6): ev(tb + 0.5 + k * 0.6, "tick", -0.3)
        ev(tb + 5.2, "pop", -0.5); ev(tb + 5.7, "pop"); ev(tb + 6.2, "thump", 0.5)
# 2 sol: pelota (tap) y donas
v = CH_T0 + CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(1):
        for k in range(5): ev(tb + 0.4 + k * 0.78, "tap", (k - 2) * 0.3)
        ev(tb + 5.2, "ding", -0.4); ev(tb + 6.2, "thump", 0.4)
# 3 campamento: tachado (stamp), caras (pop), errores bajan (tick)
v = CH_T0 + 2 * CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(2):
        ev(tb + 0.6, "stamp", 0.4); ev(tb + 1.5, "rustle")
        for k in range(4): ev(tb + 5.1 + k * 0.2, "pop", (k - 1.5) * 0.3)
        for k in range(5): ev(tb + 6.5 + k * 0.35, "tick")
        ev(tb + 8.3, "shimmer")
# 4 videollamada: aplausos (tap) y resultado (ding / thump)
v = CH_T0 + 3 * CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(3):
        for k in range(8): ev(tb + 0.3 + k * 0.63, "tap", -0.4)
        ev(tb + 5.6, "pop", -0.4); ev(tb + 6.0, "pop", 0.4)
        ev(tb + 6.9, "ding", -0.4); ev(tb + 7.4, "thump", 0.4)
# 5 moverse: reloj (tick), siluetas (pop), +80% (stamp)
v = CH_T0 + 4 * CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(4):
        for k in range(8): ev(tb + 0.3 + k * 0.5, "tick", -0.3)
        for k in range(10): ev(tb + 5.1 + k * 0.08, "tap", (k - 4.5) * 0.15)
        ev(tb + 6.4, "stamp")
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
