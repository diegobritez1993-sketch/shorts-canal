"""Video largo #12: 5 trucos con ciencia para cumplir tus propósitos 2027. 3:00, 16:9.
Pilar: Curiosidades y hábitos (metas / año nuevo). Profundiza los Shorts de propósitos (#14 hábito 66 días,
#82 nuevo comienzo, #122 agrupar tentaciones, #126 acercamiento vs. evitación) con ángulo nuevo:
"cómo cumplirlos", con 5 estudios que no se usaron en esos Shorts. Publicado el 29/12, antes de Año Nuevo.
Datos verificados el 29/12/2026:
 1 Día y hora: Milkman, Beshears, Choi, Laibson y Madrian, PNAS 2011 (PMC3127912): 3.272 empleados de una
   empresa de servicios del Medio Oeste de EE.UU. (otoño 2009); control 33,1%; anotar solo la fecha 35,6% (no signif.);
   anotar fecha y hora 37,1% (+4,2 puntos ajustado, significativo).
 2 Contarlo: Gollwitzer, Sheeran, Michalski y Seifert, Psychological Science 2009 (PDF U. Konstanz): 4 estudios;
   estudiantes de psicología y derecho; si un investigador "notaba" la intención, la cumplían menos
   (estudio 2: 41,52 vs 45,65 min trabajando casos); metas de identidad, sobre todo con compromiso fuerte;
   estudio 4: se sentían más cerca de la meta.
 3 Seguir el avance: Harkin et al., Psychological Bulletin 2016 (APA 28/10/2015): 138 estudios, 19.951 personas;
   monitorear aumenta la chance de lograrlo; más frecuente, mejor; más efecto si se anota físicamente o se reporta en público.
 4 Comodines: Sharif y Shu, OBHDP 163 (2021) (UCLA Anderson Review): reto de pasos de un mes, >270 estudiantes y
   empleados; meta difícil con días de reserva; al día siguiente de fallar volvieron 55% (reserva semanal) vs 37% (difícil);
   los de reserva lograron la meta hasta 40% más seguido.
 5 Perdonarse: Wohl, Pychyl y Bennett, Personality and Individual Differences 48(7) 2010 (BPS Research Digest):
   134 universitarios de primer año entre dos tandas de parciales; los que se perdonaron por postergar
   tuvieron menos emociones negativas, postergaron menos antes de los segundos y les fue mejor en esos exámenes.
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
def check(d, cx, cy, s, col=GREEN):
    d.line([S(cx - s * 0.5), S(cy), S(cx - s * 0.15), S(cy + s * 0.35), S(cx + s * 0.55), S(cy - s * 0.4)], fill=col, width=SI(s * 0.18), joint="curve")

def cross(d, cx, cy, s, col=R):
    for sg in (-1, 1):
        d.line([S(cx - s / 2), S(cy - sg * s / 2), S(cx + s / 2), S(cy + sg * s / 2)], fill=col, width=SI(s * 0.18))

def calendar(d, cx, cy, w, h, circled=-1, ring=0.0, top="ENERO"):
    """Hoja de almanaque 7x5; circled = índice del día marcado; ring 0..1 dibuja el círculo."""
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 22, fill=C)
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy - h / 2 + 80, 22, fill=R)
    d.rectangle([S(cx - w / 2), S(cy - h / 2 + 50), S(cx + w / 2), S(cy - h / 2 + 80)], fill=R)
    text_c(d, cx, cy - h / 2 + 40, top, "A", 48, C, bg=R)
    for k in (-1, 1):
        rrect(d, cx + k * w * 0.28 - 10, cy - h / 2 - 28, cx + k * w * 0.28 + 10, cy - h / 2 + 22, 8, fill=GRIS)
    cw = (w - 40) / 7; ch = (h - 120) / 5
    for i in range(31):
        r_, c_ = divmod(i + 3, 7)
        x = cx - w / 2 + 20 + cw * (c_ + 0.5); y = cy - h / 2 + 100 + ch * (r_ + 0.5)
        text_c(d, x, y, str(i + 1), "SemiBold", 30, (70, 70, 70), bg=C)
        if i == circled and ring > 0:
            rr = min(cw, ch) * 0.55
            d.arc([S(x - rr), S(y - rr), S(x + rr), S(y + rr)], -90, -90 + 360 * ring, fill=R, width=SI(7))

def bars2(d, cx, base, labs, vals, txts, cols, f, scale=900, w=200, gap=380, lab_w=330):
    for k in range(2):
        x = cx + (k - 0.5) * gap
        ff = ease_out(clamp(f * 2 - k * 0.6))
        hh = max(6, scale * vals[k] * ff)
        rrect(d, x - w / 2, base - hh, x + w / 2, base, 14, fill=cols[k])
        if ff > 0.3:
            text_c(d, x, base - hh - 50, txts[k], "A", 68, cols[k])
        text_fit(d, x, base + 55, labs[k], "A", 40, C, lab_w)
    d.line([S(cx - gap / 2 - w / 2 - 30), S(base), S(cx + gap / 2 + w / 2 + 30), S(base)], fill=G, width=SI(5))

def lock(d, cx, cy, s, col=Y):
    d.arc([S(cx - s * 0.3), S(cy - s * 0.75), S(cx + s * 0.3), S(cy - s * 0.05)], 180, 360, fill=col, width=SI(s * 0.12))
    d.line([S(cx - s * 0.3), S(cy - s * 0.4), S(cx - s * 0.3), S(cy - s * 0.1)], fill=col, width=SI(s * 0.12))
    d.line([S(cx + s * 0.3), S(cy - s * 0.4), S(cx + s * 0.3), S(cy - s * 0.1)], fill=col, width=SI(s * 0.12))
    rrect(d, cx - s * 0.45, cy - s * 0.15, cx + s * 0.45, cy + s * 0.5, s * 0.08, fill=col)
    circle(d, cx, cy + s * 0.15, s * 0.08, fill=K)

def card(d, cx, cy, w, h, txt, col=Y, ink=K, rot=0.0):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 16, fill=col, outline=C, width=4)
    text_c(d, cx, cy, txt, "A", h * 0.55, ink, bg=col)

def cloud(d, cx, cy, s, col):
    for dx, dy, r in ((-0.35, 0.05, 0.28), (0, -0.12, 0.36), (0.35, 0.05, 0.28), (0, 0.12, 0.3)):
        circle(d, cx + dx * s, cy + dy * s, r * s, fill=col)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.35))
        if e > 0.02:
            # 2026 → 2027 que gira como contador
            q = ease_in_out(prog(t, 0.9, 0.35))
            text_c(d, 960, 225 - q * 120, "2026", "A", 190, mix(C, K, q), scale=e)
            if q > 0: text_c(d, 960, 345 - q * 120, "2027", "A", 190, mix(K, Y, q), scale=e)
            d.rectangle([0, S(60), S(1920), S(118)], fill=K)
            d.rectangle([0, S(332), S(1920), S(420)], fill=K)
        pop_fit(d, t, 0.3, 960, 540, "¿ESTE AÑO SÍ CUMPLÍS TUS PROPÓSITOS?", 112, C, 1780)
        slide_fit(d, t, 0.8, 960, 670, "la ciencia probó qué funciona... y casi nadie lo hace", 50, C, 1650)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 640 * sc + sx, 860 - 80 * sc + sy, 960 + 640 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 857 + sy, "ANTES DEL 1 DE ENERO, MIRÁ ESTO", "A", 92, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 TRUCOS CON CIENCIA", 130, C, 1750)
        pop_fit(d, lt, 0.35, 960, 510, "PARA CUMPLIR TUS PROPÓSITOS", 120, Y, 1750)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                circle(d, cx, 720, 62 * p, fill=K2, outline=Y, width=6)
                check(d, cx, 722, 60 * p, GREEN)
        slide_fit(d, lt, 2.4, 960, 890, "cada uno con su estudio · el n.º 2 te va a sorprender", 44, C, 1600)

# ---------- visuales ----------
def vis_plan(d, lt, cx, cy):
    """Almanaque: se marca un día con círculo rojo y aparece un reloj con la hora; luego barras 33,1% vs 37,1%. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        ring = ease_in_out(prog(c, 0.6, 1.0))
        calendar(d, cx - 150, cy - 40, 520, 500, circled=11, ring=ring)
        if c > 1.8:
            p = back(prog(c, 1.8, 0.35))
            r = 120 * p
            if r > 4:
                clock(d, cx + 280, cy - 170, r, ease_out(prog(c, 2.0, 1.4)), turns=1, fill_deg=0)
        if c > 3.0:
            pop_fit(d, c, 3.0, cx + 280, cy + 60, "7:00", 90, Y, 300)
        text_c(d, cx, cy + 330, "anotá el día... y también la hora", "SemiBold", 36, G)
    else:
        cc = c - 5.5
        bars2(d, cx, cy + 210, ["SOLO EL AVISO", "DÍA Y HORA"], [0.331, 0.371], ["33,1%", "37,1%"],
              [mix(C, G, 0.4), Y], prog(cc, 0.2, 1.6))
        text_c(d, cx, cy + 340, "empleados que se vacunaron contra la gripe", "SemiBold", 34, G)
        if cc > 2.4:
            pop_fit(d, cc, 2.4, cx, cy - 310, "+4 PUNTOS CON UNA LÍNEA", 56, GREEN, 760)

def vis_secret(d, lt, cx, cy):
    """Uno guarda la meta (candado) y otro la anuncia a un público que aplaude: su barra de 'ya casi' se llena sola
    pero la de trabajo real queda más baja; luego barras de minutos. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        # el que lo cuenta
        lx, rx = cx - 230, cx + 230
        person(d, lx, cy - 60, 220, BLUE)
        q = back(prog(c, 0.4, 0.3))
        if q > 0.02:
            rrect(d, lx - 210 * q, cy - 330 - 50 * q, lx + 210 * q, cy - 330 + 50 * q, 30 * q, fill=C)
            text_c(d, lx, cy - 333, "¡ESTE AÑO SÍ!", "A", 50, K, scale=q, bg=C)
        for k in range(3):
            pp = back(prog(c, 1.0 + k * 0.25, 0.3))
            if pp > 0.02:
                x = lx - 160 + k * 160
                person(d, x, cy + 130, 110 * pp, mix(C, G, 0.5))
                heart(d, x + 40, cy + 30 - math.sin(c * 5 + k) * 10, 30 * pp, R)
        # el que se lo guarda
        person(d, rx, cy - 60, 220, GREEN)
        lock(d, rx, cy - 330, 100 * back(prog(c, 0.6, 0.3)) + 1, Y)
        # medidores de trabajo real
        for k, (x, col, f) in enumerate(((lx, BLUE, 0.55), (rx, GREEN, 0.85))):
            ff = ease_out(prog(c, 2.4 + k * 0.3, 1.6))
            rrect(d, x - 170, cy + 230, x + 170, cy + 270, 20, fill=GRIS)
            rrect(d, x - 170, cy + 230, x - 170 + 340 * f * ff + 1, cy + 270, 20, fill=col)
        text_c(d, cx, cy + 330, "tiempo dedicado a la meta (esquema)", "SemiBold", 34, G)
    else:
        cc = c - 6.0
        bars2(d, cx, cy + 210, ["NADIE LO LEYÓ", "ALGUIEN LO LEYÓ"], [45.65 / 100, 41.52 / 100], ["46 MIN", "42 MIN"],
              [GREEN, BLUE], prog(cc, 0.2, 1.6), scale=900)
        text_c(d, cx, cy + 340, "estudiantes de derecho trabajando casos", "SemiBold", 34, G)

def vis_track(d, lt, cx, cy):
    """Cuaderno de seguimiento: cruces que se llenan día a día y una línea de avance que sube; luego 138 estudios. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.5:
        x0, y0 = cx - 330, cy - 280
        rrect(d, x0 - 30, y0 - 70, x0 + 690, y0 + 440, 20, fill=C)
        for k in range(8):
            circle(d, x0 - 30, y0 - 20 + k * 60, 10, fill=K)
        text_c(d, cx + 30, y0 - 20, "MI PROPÓSITO 2027", "A", 46, K, bg=C)
        n = int(clamp(c / 4.5) * 28)
        for i in range(28):
            r_, c_ = divmod(i, 7)
            x = x0 + 50 + c_ * 92; y = y0 + 70 + r_ * 92
            rrect(d, x - 34, y - 34, x + 34, y + 34, 8, outline=(170, 170, 170), width=3)
            if i < n:
                if i in (9, 20):
                    cross(d, x, y, 36, R)
                else:
                    check(d, x, y + 2, 46, GREEN)
        text_c(d, cx, cy + 300, "una marca por día en un papel", "SemiBold", 36, G)
    else:
        cc = c - 6.5
        p = back(prog(cc, 0.1, 0.4))
        text_c(d, cx, cy - 120, "138", "A", 260, Y, scale=p)
        pop_fit(d, cc, 0.5, cx, cy + 60, "ESTUDIOS", 80, C, 600)
        slide_fit(d, cc, 1.0, cx, cy + 170, "19.951 personas", 52, C, 600)
        text_c(d, cx, cy + 330, "meta-análisis sobre seguir el propio avance", "SemiBold", 34, G)

def vis_joker(d, lt, cx, cy):
    """Semana de 7 días con pasos: un día falla (X roja) y una carta COMODÍN lo tapa; la racha sigue.
    Luego barras: volvieron al día siguiente 37% vs 55%. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        days = ["L", "M", "M", "J", "V", "S", "D"]
        n = int(clamp(c / 4.2) * 7.99)
        for i, dl in enumerate(days):
            x = cx - 360 + i * 120; y = cy - 120
            rrect(d, x - 50, y - 70, x + 50, y + 70, 16, fill=K2, outline=GRIS, width=4)
            text_c(d, x, y - 100, dl, "A", 44, C)
            if i < n:
                if i == 3:
                    if c < 2.9:
                        cross(d, x, y, 60, R)
                    else:
                        p = back(prog(c, 2.9, 0.35))
                        card(d, x, y - 40 * (1 - p), 100 * max(p, 0.05), 140 * max(p, 0.05), "C", Y)
                else:
                    check(d, x, y, 56, GREEN)
        # contador de pasos
        steps = int(clamp(c / 4.2) * 7) * 8200
        text_c(d, cx, cy + 90, fmt_num(steps) + " PASOS", "A", 70, C)
        if c > 2.9:
            pop_fit(d, c, 2.9, cx, cy + 210, "COMODÍN: LA RACHA SIGUE", 56, Y, 800)
        text_c(d, cx, cy + 330, "meta de todos los días + 2 días de reserva", "SemiBold", 34, G)
    else:
        cc = c - 6.0
        bars2(d, cx, cy + 210, ["META DURA", "CON COMODÍN"], [0.37, 0.55], ["37%", "55%"],
              [mix(C, G, 0.4), Y], prog(cc, 0.2, 1.6), scale=800)
        text_c(d, cx, cy + 340, "volvieron al día siguiente de fallar", "SemiBold", 34, G)

def vis_forgive(d, lt, cx, cy):
    """Camino con escalones: la persona tropieza; dos caminos: culpa (nube que llueve, se queda) vs. perdón
    (corazón, sigue subiendo). Ciclo 10 s."""
    c = lt % 10.0
    # escalera
    for k in range(6):
        x = cx - 380 + k * 140; y = cy + 220 - k * 80
        d.rectangle([S(x), S(y), S(x + 140), S(cy + 260)], fill=K2)
        d.line([S(x), S(y), S(x + 140), S(y)], fill=GRIS, width=SI(6))
    def pos(s):
        k = clamp(s, 0, 5.5)
        return cx - 310 + k * 140, cy + 220 - int(k) * 80
    if c < 3.0:
        s = ease_in_out(prog(c, 0.2, 1.8)) * 2.0
        x, y = pos(s)
        tilt = 0
        if c > 2.1:
            pop_fit(d, c, 2.1, x, y - 280, "¡FALLÉ!", 56, R, 300)
        person(d, x, y - 60, 120, C)
    elif c < 6.5:
        cc = c - 3.0
        x, y = pos(2.0)
        person(d, x, y - 60, 120, mix(C, G, 0.5))
        cloud(d, x, y - 220, 130, (90, 90, 100))
        for k in range(5):
            dr = (cc * 1.3 + k / 5) % 1.0
            d.line([S(x - 50 + k * 25), S(y - 190 + dr * 90), S(x - 56 + k * 25), S(y - 170 + dr * 90)], fill=BLUE, width=SI(4))
        pop_fit(d, cc, 0.3, cx + 150, cy - 330, "\"SOY UN DESASTRE\"", 56, G, 520)
        text_c(d, cx, cy + 330, "castigarse: te quedás trabado", "SemiBold", 36, G)
    else:
        cc = c - 6.5
        s = 2.0 + ease_in_out(prog(cc, 0.8, 2.2)) * 3.0
        x, y = pos(s)
        heart(d, x, y - 210 - math.sin(cc * 4) * 8, 60 * back(prog(cc, 0.1, 0.35)) + 1, R)
        person(d, x, y - 60, 120, GREEN)
        pop_fit(d, cc, 0.3, cx - 150, cy - 330, "\"LA PRÓXIMA, MEJOR\"", 56, GREEN, 560)
        text_c(d, cx, cy + 330, "perdonarse: seguís subiendo", "SemiBold", 36, G)

# ---------- capítulos ----------
CH = [
    (1, "PONELE DÍA Y HORA", vis_plan, "Milkman, Beshears, Choi, Laibson y Madrian, PNAS (2011)", [
        ("¿\"ESTE AÑO SÍ\"?", "querer no alcanza: falta el cuándo"),
        ("3.272 EMPLEADOS", "una empresa les ofreció la vacuna de la gripe"),
        ("A TODOS, EL AVISO", "con los días y lugares de vacunación"),
        ("A ALGUNOS: \"ANOTÁ\"", "una línea para escribir qué día y a qué hora"),
        ("33,1% → 37,1%", "se vacunaron más los que anotaron día y hora"),
        ("SOLO LA FECHA, NO", "anotar el día sin la hora casi no cambió nada"),
        ("EL TRUCO PARA CUMPLIR", "\"el lunes a las 7 salgo a caminar\""),
    ]),
    (2, "NO LO ANDES CONTANDO", vis_secret, "Gollwitzer, Sheeran, Michalski y Seifert, Psychological Science (2009)", [
        ("¿LO CONTÁS ENSEGUIDA?", "\"este año me pongo las pilas\""),
        ("4 EXPERIMENTOS", "con estudiantes de psicología y de derecho"),
        ("ANOTABAN SU META", "y a algunos un investigador se la leía"),
        ("SI ALGUIEN LO NOTABA...", "...le dedicaban menos tiempo a esa meta"),
        ("PARECE QUE YA AVANZASTE", "se sentían más cerca de lograrlo, sin hacerlo"),
        ("SOBRE TODO SI TE IMPORTA", "pasó con metas de \"quién quiero ser\""),
        ("EL TRUCO PARA CUMPLIR", "contá lo que hiciste, no lo que vas a hacer"),
    ]),
    (3, "ANOTÁ CÓMO VAS", vis_track, "Harkin et al., Psychological Bulletin (2016) · APA", [
        ("¿SABÉS CÓMO VENÍS?", "casi nadie registra su avance"),
        ("138 ESTUDIOS", "con 19.951 personas en total"),
        ("MIRAR TU AVANCE AYUDA", "los que lo seguían lograban más su meta"),
        ("MÁS SEGUIDO, MEJOR", "cuanto más frecuente, más chances de lograrlo"),
        ("EN PAPEL, TODAVÍA MÁS", "anotarlo físicamente sumó más efecto"),
        ("¿CONTARLO? ACÁ SÍ", "reportar el avance (no la promesa) también sumó"),
        ("EL TRUCO PARA CUMPLIR", "una marca por día en el almanaque"),
    ]),
    (4, "DATE UN COMODÍN", vis_joker, "Sharif y Shu, Org. Behavior and Human Decision Processes (2021) · UCLA", [
        ("¿TODOS LOS DÍAS SÍ O SÍ?", "una meta sin margen se rompe al primer fallo"),
        ("UN MES DE PASOS", "más de 270 estudiantes y empleados"),
        ("META DIFÍCIL + RESERVA", "algunos días para saltear, si hacía falta"),
        ("¿FALLASTE UN DÍA?", "lo que importa es si volvés al día siguiente"),
        ("37% → 55%", "volvieron al otro día: meta dura vs. con comodín"),
        ("NO ES TRAMPA", "la reserva te mantiene en carrera"),
        ("EL TRUCO PARA CUMPLIR", "meta de todos los días + 2 comodines por semana"),
    ]),
    (5, "SI FALLÁS, PERDONATE", vis_forgive, "Wohl, Pychyl y Bennett, Personality and Individual Differences (2010)", [
        ("¿FALLASTE Y TE CASTIGÁS?", "\"soy un desastre, ya fue\""),
        ("134 UNIVERSITARIOS", "de primer año, entre dos tandas de parciales"),
        ("LOS PRIMEROS PARCIALES", "contaron cuánto habían postergado estudiar"),
        ("ALGUNOS SE PERDONARON", "\"ya está, la próxima lo hago mejor\""),
        ("POSTERGARON MENOS", "antes de los segundos parciales"),
        ("MENOS BAJÓN, MEJOR NOTA", "se sintieron mejor y les fue mejor después"),
        ("EL TRUCO PARA CUMPLIR", "fallaste un día: perdonate y seguí mañana"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LOS 5 TRUCOS", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL VAS A PROBAR PRIMERO?", 130, Y, 1750)
        slide_fit(d, l2, 0.4, 960, 520, "contá en los comentarios: ¿el 1, 2, 3, 4 o 5?", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a quien todos los años dice \"este año sí\"", 40, G, 1500)
    else:
        l3 = lt - 6.0
        e = back(prog(l3, 0, 0.35))
        if e > 0.02: warning(d, 960, 330, 260 * e)
        pop_fit(d, l3, 0.2, 960, 640, "NO DIGAS QUE NO TE AVISÉ", 140, Y, 1700)

SCENES_EP = [(0, CH_T0, intro)]
for k, (n, title, vis, src, beats) in enumerate(CH):
    SCENES_EP.append(chapter(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.0, "pop"); ev(0.3, "pop", 0.2); ev(0.9, "tick", 0.4); ev(1.2, "ding", 0.4); ev(0.8, "tap"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tick", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def vend(k): return CH_T0 + k * CH_DUR + CH_DUR
def cycles(k, period=10.0):
    v = CH_T0 + k * CH_DUR + 3.0
    return [v + c * period for c in range(3) if v + c * period + 7 < vend(k)]
# 1 almanaque: círculo (rustle), reloj (tick), 7:00 (ding), barras (tap), +4 (thump)
for tb in cycles(0):
    ev(tb + 0.6, "rustle", -0.3)
    for k in range(5): ev(tb + 2.0 + k * 0.28, "tick", 0.3)
    ev(tb + 3.0, "ding", 0.3)
    ev(tb + 5.7, "tap", -0.3); ev(tb + 6.3, "tap", 0.3); ev(tb + 7.9, "thump")
# 2 secreto: globo (pop), aplausos (pop x3), candado (click), barras (tap)
for tb in cycles(1):
    ev(tb + 0.4, "pop", -0.4); ev(tb + 0.6, "click", 0.4)
    for k in range(3): ev(tb + 1.0 + k * 0.25, "pop", -0.4 + k * 0.1)
    ev(tb + 6.2, "tap", -0.3); ev(tb + 6.8, "tap", 0.3)
# 3 cuaderno: marcas (tick), 138 (stamp)
for tb in cycles(2):
    for k in range(14): ev(tb + k * 0.32, "tick", -0.4 + (k % 7) * 0.13)
    ev(tb + 6.6, "stamp"); ev(tb + 7.0, "pop"); ev(tb + 7.5, "tap")
# 4 comodín: días (tick), fallo (buzz), carta (swipe + shimmer), barras (tap)
for tb in cycles(3):
    for k in range(7): ev(tb + k * 0.6, "tick", -0.4 + k * 0.13)
    ev(tb + 2.0, "buzz", 0.0); ev(tb + 2.9, "swipe", 0.2); ev(tb + 3.1, "shimmer", 0.2)
    ev(tb + 6.2, "tap", -0.3); ev(tb + 6.8, "tap", 0.3)
# 5 escalera: pasos (tap), tropiezo (thump), lluvia (rustle), corazón (ding), subida (tick)
for tb in cycles(4):
    for k in range(4): ev(tb + 0.3 + k * 0.45, "tap", -0.3 + k * 0.1)
    ev(tb + 2.1, "thump"); ev(tb + 3.3, "rustle", 0.2)
    ev(tb + 6.6, "ding", -0.2)
    for k in range(3): ev(tb + 7.4 + k * 0.7, "tick", 0.1 * k)
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
