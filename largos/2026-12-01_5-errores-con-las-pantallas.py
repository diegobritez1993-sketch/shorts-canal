"""Video largo #4: 5 errores con las pantallas que cometemos con los chicos (sin darnos cuenta). 3:00, 16:9.
Pilar: Chicos y pantallas. Profundiza Shorts #41, #37, #29, #65, #69 con ángulo nuevo: "errores de los adultos".
Datos re-verificados el 01/12/2026:
 1 Tele de fondo: Lapierre, Piotrowski y Linebarger, Pediatrics 2012 (Journalist's Resource): casi 1.500 familias,
   chicos de 8 meses a 8 años; 232 min (3,9 h) por día; 2 años o menos: 332 min (5,5 h); 6-8 años: 163 min (2,7 h).
   Kirkorian et al., Child Development 2009: con la tele prendida, los padres hablaron menos (sin cifra en pantalla).
 2 Celu para calmar: Radesky et al., JAMA Pediatrics 2022 (ScienceDaily 12/12/2022): 422 padres y 422 chicos de 3 a 5,
   6 meses; uso frecuente asociado a más desregulación emocional (cambios bruscos de ánimo, impulsividad), sobre todo
   en varones y chicos con temperamento intenso o hiperactivos.
 3 Tecnoferencia: McDaniel y Radesky, Child Development 2017 (PMC5681450): 170 familias, chicos de ~3 años; 48% 3 o más
   interrupciones por día; solo 11% ninguna; asociada a más conductas externalizantes (frustración, hiperactividad,
   berrinches). Relación, no causa.
 4 Pantalla en la pieza: Falbe et al., Pediatrics 2015 (PMC4306800): 2.048 chicos de 4.º y 7.º grado; 54% dormía cerca
   de pantalla chica; 75% con tele en la pieza; 20,6 min menos de sueño en días de semana (tele: 18 min); pantalla
   chica (no la tele) asociada a sentir que no descansaron; se acostaban más tarde.
 5 Bebés y videos: Kuhl, Tsao y Liu, PNAS 2003 (Univ. de Washington 14/07/2003): bebés de 9 meses, 12 sesiones de 25 min
   en 4 semanas; con personas en vivo, igual que bebés de Taiwán con 10 meses de escuchar mandarín; DVD o audio: nada.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine_largo import *
import engine_largo as EL

DUR_TOTAL = 180.0
BLUE = (90, 170, 255)
GRIS = (60, 60, 60)
def SI(v): return int(round(S(v)))

# ---------- íconos propios ----------
def tv(d, cx, cy, w, h, on=True, t=0.0):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 18, fill=K2, outline=C, width=8)
    if on:
        fl = 0.5 + 0.5 * math.sin(t * 9) * math.sin(t * 3.7)
        rrect(d, cx - w / 2 + 22, cy - h / 2 + 22, cx + w / 2 - 22, cy + h / 2 - 22, 10, fill=mix(BLUE, C, 0.3 * fl))
        for k in range(3):
            yy = cy - h / 2 + 50 + k * (h - 100) / 2
            d.line([S(cx - w / 2 + 50), S(yy), S(cx - w / 2 + 50 + (w - 100) * (0.5 + 0.4 * math.sin(t * 2 + k))), S(yy)],
                   fill=mix(BLUE, K, 0.4), width=SI(10))
    d.line([S(cx - 40), S(cy + h / 2), S(cx - 70), S(cy + h / 2 + 40)], fill=C, width=SI(8))
    d.line([S(cx + 40), S(cy + h / 2), S(cx + 70), S(cy + h / 2 + 40)], fill=C, width=SI(8))

def kid(d, cx, cy, s, col):
    circle(d, cx, cy - s * 0.22, s * 0.22, fill=col)
    d.pieslice([S(cx - s * 0.3), S(cy + s * 0.02), S(cx + s * 0.3), S(cy + s * 0.6)], 180, 360, fill=col)

def baby(d, cx, cy, s, col, t=0.0):
    circle(d, cx, cy, s * 0.5, fill=col)
    circle(d, cx - s * 0.17, cy - s * 0.02, s * 0.06, fill=K)
    circle(d, cx + s * 0.17, cy - s * 0.02, s * 0.06, fill=K)
    circle(d, cx, cy + s * 0.2, s * 0.08, fill=K)
    d.arc([S(cx - s * 0.1), S(cy - s * 0.62), S(cx + s * 0.1), S(cy - s * 0.42)], 180, 0, fill=col, width=SI(6))

def bed(d, cx, cy, w):
    rrect(d, cx - w / 2, cy - 30, cx + w / 2, cy + 40, 14, fill=(70, 80, 120))
    rrect(d, cx - w / 2, cy - 110, cx - w / 2 + 26, cy + 90, 8, fill=(110, 90, 70))
    rrect(d, cx + w / 2 - 26, cy - 60, cx + w / 2, cy + 90, 8, fill=(110, 90, 70))
    rrect(d, cx - w / 2 + 34, cy - 75, cx - w / 2 + 150, cy - 30, 18, fill=C)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.4))
        if e > 0.02:
            sx, sy = shake(t, 1.2, 0.5, 8)
            kid(d, 860 + sx, 260 + sy, 260 * e, C)
            phone(d, 1060 + sx, 250 + sy, 120 * e, 220 * e, buzz=1.0 if 1.0 < t < 2.2 else 0.0, t=t)
        pop_fit(d, t, 0.3, 960, 540, "¿LES HACEMOS MAL SIN QUERER?", 120, C, 1750)
        slide_fit(d, t, 0.8, 960, 670, "con las pantallas, todos los días, en casa", 52, C, 1500)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 560 * sc + sx, 860 - 80 * sc + sy, 960 + 560 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 857 + sy, "Y NI NOS DAMOS CUENTA", "A", 110, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 ERRORES CON LAS PANTALLAS", 120, C, 1700)
        pop_fit(d, lt, 0.35, 960, 510, "QUE HACEMOS CON LOS CHICOS", 120, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                circle(d, cx, 720, 62 * p, fill=K2, outline=R, width=6)
                text_c(d, cx, 718, str(k + 1), "A", 70, Y, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 880, "cada uno con su estudio · y el n.º 3 lo hacemos casi todos", 44, C, 1600)

# ---------- visuales ----------
def vis_tv(d, lt, cx, cy):
    """Tele prendida en un rincón, chico jugando, y barras de horas por edad. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        tv(d, cx - 200, cy - 200, 300, 200, True, lt)
        # ondas de sonido
        for k in range(3):
            r = 60 + ((lt * 80 + k * 50) % 150)
            d.arc([S(cx - 30 - r), S(cy - 200 - r), S(cx - 30 + r), S(cy - 200 + r)], -40, 40,
                  fill=mix(K, BLUE, 1 - (r - 60) / 150), width=SI(8))
        kid(d, cx + 180, cy + 60, 200, C)
        # bloques de juguete
        for k, col in enumerate((R, Y, GREEN)):
            rrect(d, cx + 40 + k * 70, cy + 160, cx + 100 + k * 70, cy + 220, 8, fill=col)
        text_c(d, cx - 200, cy + 60, "NADIE LA MIRA", "A", 48, G)
        text_c(d, cx, cy + 330, "pero queda prendida de fondo", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        data = [("0-2 AÑOS", 5.5, R), ("PROMEDIO", 3.9, Y), ("6-8 AÑOS", 2.7, C)]
        base = cy + 200
        for k, (lab, h, col) in enumerate(data):
            x = cx - 250 + k * 250
            f = ease_out(prog(cc, 0.2 + k * 0.4, 0.9))
            hh = 450 * h / 5.5 * f
            if hh > 4:
                rrect(d, x - 80, base - hh, x + 80, base, 14, fill=col)
            if f > 0.05:
                text_c(d, x, base - hh - 50, f"{h * f:.1f} H".replace(".", ","), "A", 56, col)
            text_c(d, x, base + 50, lab, "A", 40, C)
        d.line([S(cx - 360), S(base), S(cx + 360), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 330, "horas por día de tele de fondo", "SemiBold", 40, G)

def vis_calm(d, lt, cx, cy):
    """Termómetro de berrinche: sube, aparece el celu y baja de golpe; después '6 meses' y vuelve a oscilar más. Ciclo 10 s."""
    c = lt % 10.0
    tx, ty0, ty1 = cx - 230, cy - 340, cy + 120
    rrect(d, tx - 50, ty0, tx + 50, ty1, 50, fill=K2, outline=C, width=8)
    circle(d, tx, ty1 + 20, 75, fill=K2, outline=C, width=8)
    if c < 5.0:
        lvl = 0.85 * ease_out(prog(c, 0.2, 1.6)) + 0.04 * math.sin(lt * 12)
        if c > 2.4:
            lvl = lerp(lvl, 0.12, ease_out(prog(c, 2.4, 0.4)))
        lab = "BERRINCHE" if c < 2.4 else "CALMA... ¿?"
    else:
        cc = c - 5.0
        lvl = 0.5 + 0.38 * math.sin(cc * 5.5) * ease_out(prog(cc, 0.8, 1.0))
        lab = "SUBE Y BAJA"
    lvl = clamp(lvl, 0.05, 0.95)
    col = mix(Y, R, lvl)
    circle(d, tx, ty1 + 20, 58, fill=col)
    top = ty1 - (ty1 - ty0 - 40) * lvl
    rrect(d, tx - 30, top, tx + 30, ty1 + 10, 30, fill=col)
    text_c(d, tx, ty1 + 125, lab, "A", 42, col)
    if c < 5.0:
        kid(d, cx + 170, cy - 20, 240, C)
        if c < 2.4:
            for k in range(2):  # lágrimas
                yy = cy - 90 + ((lt * 160 + k * 60) % 120)
                circle(d, cx + 130 + k * 80, yy, 10, fill=BLUE)
        if c > 1.9:
            p = back(prog(c, 1.9, 0.3))
            phone(d, cx + 280, cy + 140, 130 * p + 1, 230 * p + 1, t=lt)
        text_c(d, cx, cy + 330, "funciona en el momento", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        p = back(prog(cc, 0.1, 0.3))
        if p > 0.02:
            rrect(d, cx + 40, cy - 260, cx + 320, cy - 40, 24, fill=K2, outline=Y, width=6)
            rrect(d, cx + 40, cy - 260, cx + 320, cy - 190, 24, fill=Y)
            text_c(d, cx + 180, cy - 226, "6 MESES", "A", 46, K, scale=p, bg=Y)
            text_c(d, cx + 180, cy - 115, "DESPUÉS", "A", 50, C, scale=p, bg=K2)
        text_c(d, cx + 180, cy + 60, "más cambios", "SemiBold", 40, C)
        text_c(d, cx + 180, cy + 110, "de humor", "SemiBold", 40, C)
        text_c(d, cx, cy + 330, "si se vuelve costumbre", "SemiBold", 40, G)

def vis_techno(d, lt, cx, cy):
    """Chico habla (globos), el celu del adulto vibra y corta la charla; contador de interrupciones y dona 48%. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        kid(d, cx - 230, cy + 40, 220, C)
        person(d, cx + 220, cy + 20, 330, mix(C, K, 0.25))
        buzz = 1.0 if (c % 1.8) > 1.0 else 0.0
        phone(d, cx + 220, cy + 140, 90, 160, buzz=buzz, t=lt, outline=Y)
        n = int(c // 1.8) + 1
        for k in range(min(n, 3)):
            bx = cx - 120 + k * 40
            by = cy - 230 + k * 0  # globos en fila
            p = back(prog(c, k * 1.8, 0.3))
            if p > 0.02:
                bubble(d, cx - 250 + k * 130, cy - 230, 110 * p, C)
                # cortado
                q = prog(c, k * 1.8 + 1.0, 0.25)
                if q > 0:
                    x0, y0 = cx - 250 + k * 130 - 50, cy - 280
                    d.line([S(x0), S(y0), S(x0 + 100 * q), S(y0 + 100 * q)], fill=R, width=SI(12))
        text_c(d, cx + 240, cy - 300, f"{min(n, 3)}", "A", 110, R)
        text_c(d, cx + 240, cy - 220, "interrupciones", "SemiBold", 34, G)
        text_c(d, cx, cy + 330, "\"esperá, ya te escucho...\"", "SemiBold", 40, G)
    else:
        cc = c - 5.5
        f1 = 0.48 * ease_out(prog(cc, 0.2, 1.2))
        f2 = 0.11 * ease_out(prog(cc, 1.4, 1.0))
        donut(d, cx - 190, cy - 60, 170, f1, f"{int(round(f1 * 100))}%", R)
        donut(d, cx + 190, cy - 60, 170, f2, f"{int(round(f2 * 100))}%", GREEN)
        text_c(d, cx - 190, cy + 160, "3 O MÁS POR DÍA", "A", 40, C)
        if cc > 1.4:
            text_c(d, cx + 190, cy + 160, "NINGUNA", "A", 40, C)
        text_c(d, cx, cy + 330, "padres que contaron interrupciones", "SemiBold", 40, G)

def vis_night(d, lt, cx, cy):
    """Pieza de noche: cama, luna, celu que se ilumina en la mesita; reloj que pierde 20 min. Ciclo 9 s."""
    c = lt % 9.0
    rnd = random.Random(7)
    for k in range(18):
        x, y = cx + rnd.uniform(-380, 380), cy + rnd.uniform(-380, -150)
        tw = 0.5 + 0.5 * math.sin(lt * rnd.uniform(1.5, 4) + k)
        circle(d, x, y, rnd.uniform(2, 5), fill=mix(K, C, 0.4 * tw))
    moon(d, cx + 270, cy - 300, 60, Y)
    bed(d, cx - 60, cy + 40, 460)
    # chico acostado (cabeza)
    circle(d, cx - 200, cy - 55, 40, fill=C)
    # mesita y celu
    rrect(d, cx + 230, cy - 10, cx + 340, cy + 130, 10, fill=(110, 90, 70))
    lit = (c % 3.0) < 1.2
    if lit:
        circle(d, cx + 285, cy - 70, 90, fill=mix(K, BLUE, 0.25))
    phone(d, cx + 285, cy - 70, 70, 120, body=BLUE if lit else K2, buzz=1.0 if lit else 0.0, t=lt)
    if lit:
        circle(d, cx - 170, cy - 60, 9, fill=K)   # ojo abierto
    else:
        zzz(d, cx - 150, cy - 140, lt)
    # reloj que pierde minutos
    f = ease_out(prog(c, 3.5, 2.0))
    clock(d, cx - 220, cy + 260, 70, f, turns=1, fill_deg=120)
    if f > 0.05:
        text_c(d, cx + 40, cy + 260, f"-{int(round(20 * f))} MIN", "A", 80, R)
    text_c(d, cx, cy + 370, "de sueño por noche de escuela", "SemiBold", 36, G)

def vis_baby(d, lt, cx, cy):
    """Bebé y tres fuentes del idioma: persona, video y audio; barras de 'aprendió'. Ciclo 10 s."""
    c = lt % 10.0
    baby(d, cx, cy - 250, 150, C, lt)
    srcs = [("PERSONA", GREEN, 1.0), ("VIDEO", R, 0.0), ("AUDIO", R, 0.0)]
    for k, (lab, col, val) in enumerate(srcs):
        x = cx - 260 + k * 260
        y = cy - 20
        p = back(prog(c, 0.3 + k * 0.4, 0.3))
        if p < 0.02:
            continue
        if k == 0:
            person(d, x, y + 20, 160 * p, C)
        elif k == 1:
            tv(d, x, y, 150 * p + 1, 100 * p + 1, True, lt)
        else:
            circle(d, x, y, 55 * p, outline=C, width=8)
            circle(d, x, y, 18 * p, fill=C)
        text_c(d, x, y + 100, lab, "A", 42, C)
        # barra de aprendizaje
        f = ease_out(prog(c, 2.5 + k * 0.5, 1.2)) * val
        rrect(d, x - 90, y + 150, x + 90, y + 190, 20, fill=GRIS)
        if f > 0.05:
            rrect(d, x - 90, y + 150, x - 90 + 180 * f, y + 190, 20, fill=col)
        if c > 2.9 + k * 0.5:
            q = back(prog(c, 2.9 + k * 0.5, 0.3))
            text_c(d, x, y + 250, "APRENDIÓ" if val else "NADA", "A", 46, GREEN if val else R, scale=q)
    text_c(d, cx, cy + 340, "el idioma se aprende de una persona", "SemiBold", 40, G)

# ---------- capítulos ----------
CH = [
    (1, "LA TELE DE FONDO", vis_tv, "Lapierre y otros, Pediatrics (2012) · Kirkorian y otros, Child Development (2009)", [
        ("NADIE LA MIRA, PERO SUENA", "la tele prendida \"de compañía\" todo el día"),
        ("CASI 1.500 FAMILIAS", "en EE.UU., con chicos de 8 meses a 8 años"),
        ("3,9 HORAS POR DÍA", "de tele de fondo, en promedio, por chico"),
        ("BEBÉS: 5,5 HORAS", "en los de 2 años o menos, todavía más"),
        ("6 A 8 AÑOS: 2,7 HORAS", "baja con la edad, pero sigue siendo mucho"),
        ("MENOS CHARLA EN CASA", "con la tele prendida, los padres hablan menos"),
        ("EL TRUCO PARA FRENAR", "si nadie la mira, apagala; y nada de tele en la pieza"),
    ]),
    (2, "EL CELU PARA CALMARLO", vis_calm, "Radesky y otros, Univ. de Michigan, JAMA Pediatrics (2022)", [
        ("¿LLORA? TOMÁ EL CELU", "funciona en el momento... ¿y después?"),
        ("422 FAMILIAS", "chicos de 3 a 5 años, Universidad de Michigan"),
        ("SEIS MESES DE ESTUDIO", "cuánto usaban el celu para calmarlos"),
        ("MÁS CAMBIOS DE HUMOR", "de triste a eufórico de golpe, y más impulsividad"),
        ("SOBRE TODO EN VARONES", "y en chicos de temperamento muy intenso"),
        ("DISTRAE, PERO NO ENSEÑA", "no practica calmarse (es relación, no causa)"),
        ("EL TRUCO PARA FRENAR", "abrazo, moverse, música o ponerle nombre a lo que siente"),
    ]),
    (3, "TE HABLA Y MIRÁS EL CELU", vis_techno, "McDaniel y Radesky, Child Development (2017)", [
        ("SE LLAMA \"TECNOFERENCIA\"", "cuando la pantalla corta un momento juntos"),
        ("170 FAMILIAS", "mamás y papás de chicos de unos 3 años"),
        ("48%: 3 O MÁS POR DÍA", "interrupciones por un aparato, en un día normal"),
        ("SOLO 11%: NINGUNA", "casi todos lo hacemos, aunque sea un poco"),
        ("MÁS BERRINCHES", "y más frustración e hiperactividad en los chicos"),
        ("RELACIÓN, NO CAUSA", "no es para sentir culpa: es para darse cuenta"),
        ("EL TRUCO PARA FRENAR", "comidas y juegos sin celu: dejalo en otra pieza"),
    ]),
    (4, "EL CELU EN SU PIEZA", vis_night, "Falbe y otros, Pediatrics (2015)", [
        ("¿DÓNDE DUERME EL CELU?", "si es al lado de su cama, ojo con esto"),
        ("2.048 CHICOS", "de 4.º y 7.º grado, en Massachusetts"),
        ("54% DORMÍA CON PANTALLA", "celu o tablet cerca de la cama"),
        ("20 MINUTOS MENOS", "de sueño por noche, en días de escuela"),
        ("SE ACOSTABAN MÁS TARDE", "y sentían más seguido que no descansaron"),
        ("CON TELE: 18 MIN MENOS", "y el 75% tenía tele en la pieza"),
        ("EL TRUCO PARA FRENAR", "el celu duerme afuera: cargador en el living"),
    ]),
    (5, "VIDEOS PARA APRENDER", vis_baby, "Kuhl, Tsao y Liu, Univ. de Washington, PNAS (2003)", [
        ("¿VIDEOS PARA QUE APRENDA?", "idiomas, palabras, \"estimulación\"..."),
        ("BEBÉS DE 9 MESES", "en EE.UU., escucharon chino mandarín"),
        ("12 SESIONES DE 25 MIN", "en 4 semanas: menos de 5 horas en total"),
        ("CON PERSONAS EN VIVO", "aprendieron a distinguir sonidos del mandarín"),
        ("COMO BEBÉS DE TAIWÁN", "que lo venían escuchando hacía 10 meses"),
        ("CON VIDEO O AUDIO: NADA", "mismo idioma y mismo tiempo, sin aprendizaje"),
        ("EL TRUCO PARA FRENAR", "hablale y cantale mirándolo: vos sos el mejor video"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_err(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'error n de 5' en rojo."""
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
            slide_fit(d, lt, 0.8, 960, 820, f"error {n} de 5", 44, R, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LOS 5 ERRORES", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL PASA EN TU CASA?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios, sin culpa", 52, C, 1400)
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
    SCENES_EP.append(chapter_err(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.0, "pop"); ev(0.3, "pop", -0.3); ev(0.8, "tap"); ev(1.0, "buzz"); ev(1.6, "buzz"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def vend(k): return CH_T0 + k * CH_DUR + CH_DUR
# 1 tele: rustle de fondo y barras
v = CH_T0 + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(0):
        ev(tb + 0.2, "rustle", -0.4); ev(tb + 2.5, "rustle", -0.4)
        for k in range(3): ev(tb + 5.2 + k * 0.4, "tick", (k - 1) * 0.4)
        ev(tb + 6.4, "thump")
# 2 calmar: lágrimas (tap), celu (ding), 6 meses (stamp)
v = CH_T0 + CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 6 < vend(1):
        ev(tb + 0.6, "tap"); ev(tb + 1.2, "tap"); ev(tb + 1.9, "ding"); ev(tb + 2.5, "shimmer"); ev(tb + 5.1, "stamp")
# 3 tecnoferencia: buzz cada interrupción, donas
v = CH_T0 + 2 * CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 7 < vend(2):
        for k in range(3): ev(tb + k * 1.8, "pop", -0.4); ev(tb + k * 1.8 + 1.0, "buzz", 0.4)
        ev(tb + 5.7, "thump"); ev(tb + 6.9, "tick")
# 4 noche: buzz del celu y tick del reloj
v = CH_T0 + 3 * CH_DUR + 3.0
for c in range(4):
    tb = v + c * 9
    if tb + 6 < vend(3):
        for k in range(3): ev(tb + k * 3.0, "buzz", 0.4)
        for k in range(4): ev(tb + 3.6 + k * 0.5, "tick", -0.3)
# 5 bebé: apariciones y resultado
v = CH_T0 + 4 * CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 4 < vend(4):
        for k in range(3): ev(tb + 0.3 + k * 0.4, "pop", (k - 1) * 0.5)
        ev(tb + 2.9, "ding", -0.5); ev(tb + 3.4, "thump"); ev(tb + 3.9, "thump", 0.5)
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
