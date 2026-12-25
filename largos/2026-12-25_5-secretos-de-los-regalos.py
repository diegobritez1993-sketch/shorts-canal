"""Video largo #11: 5 cosas que la ciencia sabe de los regalos. 3:00, 16:9.
Pilar: Curiosidades y hábitos (regalos / dinero / vínculos). Profundiza Shorts #26 (gastar en otros), #107
(experiencias vs. cosas), #111 (regalo mal envuelto) y #118 (pedido vs. sorpresa) con ángulo nuevo:
"qué regalo gusta de verdad vs. lo que cree el que regala", con estudios que no se usaron en esos Shorts.
Publicado el 25/12, pensando en Reyes (6 de enero).
Datos verificados el 25/12/2026:
 1 Precio: Flynn y Adams, "Money can't buy love", J. Exp. Soc. Psychol. 2009 (online 18/11/2008; Stanford GSB
   01/12/2008; Science News): 3 estudios; 33 recién comprometidos (anillos), 232 adultos (regalos de cumple),
   197 (CD o iPod de graduación). Los que regalan creen que lo caro se valora más; los que reciben lo agradecen igual.
 2 Lo práctico: Baskin, Wakslak, Trope y Novemsky, J. Consumer Research 2014 (Yale Insights 26/03/2014):
   8 estudios en clase + 1 de campo con amigos; el que regala elige lo deseable, el que recibe prefiere lo factible;
   vale de restaurante italiano top a 1 hora vs. uno más simple a 5 minutos.
 3 Experiencias: Chan y Mogilner, J. Consumer Research 2017 (online dic. 2016; ScienceDaily 15/12/2016; U. de Toronto):
   4 estudios; las experiencias acercan más al que recibe con el que regala, porque despiertan más emoción;
   78% dijo que su último regalo fue material; regalos materiales con emoción (foto enmarcada) también sumaron.
 4 Volver a regalar: Adams, Flynn y Norton, Psychological Science 23(10), 2012 (Stanford GSB 17/12/2012 + paper):
   el que recibe sobreestima cuánto se ofende el que regaló; para el que regala tirarlo es peor que pasarlo;
   el que regala siente que el regalo ya es del otro; "Día Nacional del Re-regalo": ~30% lo pasó vs. ~9% sin el aviso (71 estudiantes).
 5 Dar: Aknin, Hamlin y Dunn, PLoS ONE 2012 (PMC3375233): 20 nenes de unos 23 meses, títere "Monkey", galletitas;
   más felices al dar que al recibir; más todavía al dar una galletita propia (caras puntuadas por codificadores ciegos).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine_largo import *
import engine_largo as EL

DUR_TOTAL = 180.0
BLUE = (90, 170, 255)
GRIS = (60, 60, 60)
BROWN = (150, 100, 60)
def SI(v): return int(round(S(v)))
def lerp_col(a, b, p): return mix(a, b, clamp(p))

# ---------- íconos propios ----------
def gift(d, cx, cy, s, col=R, rib=Y, lid=0.0):
    """Caja de regalo de lado s; lid 0..1 levanta la tapa."""
    rrect(d, cx - s / 2, cy - s * 0.3, cx + s / 2, cy + s / 2, s * 0.06, fill=col)
    d.rectangle([S(cx - s * 0.07), S(cy - s * 0.3), S(cx + s * 0.07), S(cy + s / 2)], fill=rib)
    ly = cy - s * 0.3 - lid * s * 0.5
    rrect(d, cx - s * 0.56, ly - s * 0.16, cx + s * 0.56, ly + s * 0.02, s * 0.04, fill=mix(col, C, 0.15))
    d.rectangle([S(cx - s * 0.07), S(ly - s * 0.16), S(cx + s * 0.07), S(ly + s * 0.02)], fill=rib)
    for sg in (-1, 1):
        d.ellipse([S(cx + sg * s * 0.2 - s * 0.14), S(ly - s * 0.32), S(cx + sg * s * 0.2 + s * 0.14), S(ly - s * 0.12)], outline=rib, width=SI(s * 0.05))

def tag(d, cx, cy, w, txt, col=Y, ink=K):
    """Etiqueta de precio."""
    h = w * 0.42
    d.polygon([(S(cx - w / 2), S(cy)), (S(cx - w / 2 + h / 2), S(cy - h / 2)), (S(cx + w / 2), S(cy - h / 2)),
               (S(cx + w / 2), S(cy + h / 2)), (S(cx - w / 2 + h / 2), S(cy + h / 2))], fill=col)
    circle(d, cx - w / 2 + h * 0.45, cy, h * 0.1, fill=K)
    text_c(d, cx + h * 0.2, cy - 3, txt, "A", h * 0.62, ink, bg=col)

def check(d, cx, cy, s, col=GREEN):
    d.line([S(cx - s * 0.5), S(cy), S(cx - s * 0.15), S(cy + s * 0.35), S(cx + s * 0.55), S(cy - s * 0.4)], fill=col, width=SI(s * 0.18), joint="curve")

def note(d, cx, cy, s, col=Y):
    circle(d, cx, cy, s * 0.22, fill=col)
    d.line([S(cx + s * 0.19), S(cy), S(cx + s * 0.19), S(cy - s * 0.8)], fill=col, width=SI(s * 0.1))
    d.line([S(cx + s * 0.19), S(cy - s * 0.8), S(cx + s * 0.5), S(cy - s * 0.6)], fill=col, width=SI(s * 0.1))

def cookie(d, cx, cy, r):
    circle(d, cx, cy, r, fill=BROWN)
    for a in (0.3, 2.2, 4.1):
        circle(d, cx + math.cos(a) * r * 0.45, cy + math.sin(a) * r * 0.45, r * 0.16, fill=(80, 50, 30))

def monkey(d, cx, cy, s, mouth=0.0):
    """Títere genérico (mono simple) dibujado con círculos."""
    for sg in (-1, 1):
        circle(d, cx + sg * s * 0.42, cy - s * 0.05, s * 0.16, fill=BROWN)
        circle(d, cx + sg * s * 0.42, cy - s * 0.05, s * 0.08, fill=(220, 180, 140))
    circle(d, cx, cy, s * 0.38, fill=BROWN)
    d.ellipse([S(cx - s * 0.26), S(cy - s * 0.05), S(cx + s * 0.26), S(cy + s * 0.32)], fill=(220, 180, 140))
    for sg in (-1, 1):
        circle(d, cx + sg * s * 0.13, cy - s * 0.12, s * 0.06, fill=K)
    mh = s * (0.03 + 0.1 * mouth)
    d.ellipse([S(cx - s * 0.1), S(cy + s * 0.15 - mh), S(cx + s * 0.1), S(cy + s * 0.15 + mh)], fill=K)

def kid_face(d, cx, cy, r, smile):
    """Carita: smile 0 (neutra) .. 1 (sonrisa grande)."""
    circle(d, cx, cy, r, fill=(240, 200, 160))
    for sg in (-1, 1):
        circle(d, cx + sg * r * 0.35, cy - r * 0.15, r * 0.09, fill=K)
    w = r * (0.3 + 0.25 * smile)
    if smile < 0.15:
        d.line([S(cx - w), S(cy + r * 0.35), S(cx + w), S(cy + r * 0.35)], fill=K, width=SI(r * 0.08))
    else:
        h = r * 0.5 * smile
        d.arc([S(cx - w), S(cy + r * 0.35 - h), S(cx + w), S(cy + r * 0.35 + h)], 0, 180, fill=K, width=SI(r * 0.08))

def meter(d, x, y0, y1, w, f, col, lab):
    rrect(d, x - w / 2, y0, x + w / 2, y1, 16, fill=GRIS)
    hh = max(4, (y1 - y0) * clamp(f))
    rrect(d, x - w / 2, y1 - hh, x + w / 2, y1, 16, fill=col)
    text_fit(d, x, y1 + 50, lab, "A", 38, C, w + 120)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.4))
        if e > 0.02:
            for k, col in enumerate((R, BLUE, GREEN)):
                x = 960 + (k - 1) * 230
                bob = math.sin(t * 3 + k) * 8
                gift(d, x, 220 + bob, 150 * e, col, Y, lid=0.15 * (1 + math.sin(t * 4 + k * 2)) if t > 0.5 else 0)
        pop_fit(d, t, 0.3, 960, 540, "¿ACERTASTE CON TUS REGALOS?", 120, C, 1750)
        slide_fit(d, t, 0.8, 960, 670, "la ciencia estudió qué regalo gusta de verdad... y no es lo que creés", 50, C, 1650)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 600 * sc + sx, 860 - 80 * sc + sy, 960 + 600 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 857 + sy, "ANTES DE REYES, MIRÁ ESTO", "A", 100, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 COSAS QUE LA CIENCIA SABE", 120, C, 1750)
        pop_fit(d, lt, 0.35, 960, 510, "DE LOS REGALOS", 120, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                gift(d, cx, 730, 110 * p, (R, BLUE, GREEN, R, BLUE)[k], Y)
                text_c(d, cx, 752, str(k + 1), "A", 54, C, scale=p, bg=(R, BLUE, GREEN, R, BLUE)[k])
        slide_fit(d, lt, 2.4, 960, 890, "cada una con su estudio · la n.º 5 la probaron con bebés", 44, C, 1600)

# ---------- visuales ----------
def vis_price(d, lt, cx, cy):
    """Etiqueta de precio que sube; dos medidores: lo que espera el que regala (sube) vs. lo que siente el que recibe (igual). Ciclo 10 s."""
    c = lt % 10.0
    prices = ["$ 20", "$ 100", "$ 500"]
    k = min(2, int(c / 2.6))
    gift(d, cx - 230, cy - 170, 190, R, Y)
    p = back(clamp((c - k * 2.6) / 0.35))
    tag(d, cx - 230, cy + 20, 230 * p + 1, prices[k], Y)
    base_top, base_bot = cy - 330, cy + 200
    f_giver = 0.3 + 0.3 * k + 0.3 * clamp((c - k * 2.6) / 2.6) * (k < 2)
    f_giver = min(0.95, f_giver)
    meter(d, cx + 110, base_top, base_bot, 120, f_giver if c < 8 else 0.95, Y, "EL QUE DA")
    meter(d, cx + 320, base_top, base_bot, 120, 0.55, GREEN, "EL QUE RECIBE")
    heart(d, cx + 320, base_top - 45, 60, R)
    if c > 8.0:
        pop_fit(d, c, 8.0, cx + 215, cy + 320, "EL PRECIO NO SUMA", 54, Y, 520)
    else:
        text_c(d, cx, cy + 320, "cuánto se valora el regalo (esquema)", "SemiBold", 36, G)

def place(d, x, y, col, label, stars_n):
    rrect(d, x - 80, y - 60, x + 80, y + 60, 16, fill=col)
    d.polygon([(S(x - 100), S(y - 60)), (S(x + 100), S(y - 60)), (S(x + 70), S(y - 110)), (S(x - 70), S(y - 110))], fill=mix(col, C, 0.25))
    rrect(d, x - 20, y + 5, x + 20, y + 60, 6, fill=K)
    for s in range(stars_n):
        sx_ = x - (stars_n - 1) * 22 + s * 44
        d.polygon([(S(sx_ + 16 * math.cos(a)), S(y - 135 + 16 * math.sin(a))) for a in [-math.pi / 2 + i * math.pi / 5 for i in range(10)][::1]] if False else
                  [(S(sx_ + (16 if i % 2 == 0 else 7) * math.cos(-math.pi / 2 + i * math.pi / 5)), S(y - 135 + (16 if i % 2 == 0 else 7) * math.sin(-math.pi / 2 + i * math.pi / 5))) for i in range(10)], fill=Y)
    text_c(d, x, y + 105, label, "A", 40, C)

def vis_map(d, lt, cx, cy):
    """Mapa: casa en el centro, restaurante top lejos y otro simple cerca; el que da apunta lejos, el que recibe cerca. Ciclo 10 s."""
    c = lt % 10.0
    hx, hy = cx - 320, cy + 150
    far = (cx + 300, cy - 110); near = (cx - 60, cy + 150)
    # caminos
    for x in range(int(hx + 60), int(far[0] - 90), 34):
        q = (x - hx) / (far[0] - hx)
        y = lerp(hy - 20, far[1] + 40, q)
        circle(d, x, y, 6, fill=GRIS)
    d.line([S(hx + 60), S(hy + 40), S(near[0] - 90), S(near[1] + 40)], fill=GRIS, width=SI(8))
    # casa
    rrect(d, hx - 60, hy - 30, hx + 60, hy + 70, 8, fill=C)
    d.polygon([(S(hx - 80), S(hy - 30)), (S(hx + 80), S(hy - 30)), (S(hx), S(hy - 100))], fill=C)
    place(d, far[0], far[1], (120, 40, 60), "A 1 HORA", 5)
    place(d, near[0], near[1], GRIS, "A 5 MIN", 3)
    giver = c < 5.0
    cc = c if giver else c - 5.0
    tx, ty = far if giver else near
    q = ease_in_out(prog(cc, 0.6, 1.8))
    px, py = lerp(hx, tx, q), lerp(hy - 20, ty + 20, q)
    person(d, px, py + 10, 110, Y if giver else GREEN)
    text_c(d, cx, cy - 340, "LO QUE ELIGE EL QUE DA" if giver else "LO QUE QUIERE EL QUE RECIBE", "A", 52, Y if giver else GREEN)
    if cc > 2.6:
        pp = back(prog(cc, 2.6, 0.3))
        circle(d, tx + 110, ty - 80, 40 * pp, fill=K2, outline=Y if giver else GREEN, width=5)
        check(d, tx + 110, ty - 80, 44 * pp, Y if giver else GREEN)
    text_c(d, cx, cy + 340, "un vale para cenar comida italiana", "SemiBold", 36, G)

def vis_concert(d, lt, cx, cy):
    """Caja que se abre y salen entradas + notas; dos personas unidas por un hilo de corazones; luego 78% cosas. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        lid = ease_out(prog(c, 0.4, 0.5))
        gift(d, cx, cy + 120, 220, BLUE, Y, lid=lid)
        if c > 0.8:
            q = ease_out(prog(c, 0.8, 0.8))
            ty = cy + 40 - q * 260
            rrect(d, cx - 150, ty - 55, cx + 150, ty + 55, 14, fill=Y)
            d.line([S(cx + 70), S(ty - 50), S(cx + 70), S(ty + 50)], fill=K, width=SI(4))
            text_c(d, cx - 40, ty - 3, "ENTRADA", "A", 44, K, bg=Y)
            text_c(d, cx + 110, ty - 3, "x2", "A", 40, K, bg=Y)
            for k in range(4):
                np_ = (c * 0.6 + k / 4) % 1.0
                note(d, cx - 280 + k * 180 + math.sin(c * 2 + k) * 20, cy - 100 - np_ * 200, 60, mix(K, Y, 1 - np_))
        if c > 2.4:
            person(d, cx - 330, cy + 150, 200, C)
            person(d, cx + 330, cy + 150, 200, BLUE)
            f = ease_out(prog(c, 2.6, 2.0))
            for k in range(5):
                if k / 5 < f:
                    x = lerp(cx - 230, cx + 230, (k + 0.5) / 5)
                    heart(d, x, cy + 300 + math.sin(c * 4 + k) * 8, 40, R)
        text_c(d, cx, cy + 370, "una salida juntos: un recital, una cena", "SemiBold", 34, G)
    else:
        cc = c - 6.0
        f = ease_out(prog(cc, 0.2, 1.4))
        # 100 cuadraditos: 78 cosas (gris), 22 experiencias (amarillo)
        for i in range(100):
            if i / 100 > f: break
            x = cx - 270 + (i % 10) * 60
            y = cy - 300 + (i // 10) * 52
            rrect(d, x - 22, y - 20, x + 22, y + 20, 6, fill=mix(C, G, 0.35) if i < 78 else Y)
        if cc > 1.6:
            pop_fit(d, cc, 1.6, cx, cy + 290, "78% REGALÓ UNA COSA", 64, C, 700)
        text_c(d, cx, cy + 370, "su último regalo fue un objeto", "SemiBold", 34, G)

def vis_regift(d, lt, cx, cy):
    """Un regalo pasa de A a B y de B a C; termómetro de ofensa: lo que creés vs. lo que siente; luego 9% vs 30%. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        xs = [cx - 320, cx, cx + 320]
        cols = [Y, C, BLUE]
        labs = ["TE LO DIO", "VOS", "OTRA PERSONA"]
        for x, col, lab in zip(xs, cols, labs):
            person(d, x, cy - 80, 200, col)
            text_c(d, x, cy + 70, lab, "A", 36, C)
        q1 = ease_in_out(prog(c, 0.3, 1.0)); q2 = ease_in_out(prog(c, 2.0, 1.0))
        gx = lerp(xs[0], xs[1], q1) if c < 2.0 else lerp(xs[1], xs[2], q2)
        gy = cy - 190 - math.sin(math.pi * (q1 if c < 2.0 else q2)) * 60
        gift(d, gx, gy, 90, GREEN, Y)
        # ofensa
        if c > 3.2:
            for k, (lab, v, col) in enumerate([("LO QUE CREÉS", 0.72, R), ("LO QUE SIENTE", 0.32, GREEN)]):
                y = cy + 160 + k * 90
                f = ease_out(prog(c, 3.4 + k * 0.8, 0.9))
                text_l(d, cx - 400, y, lab, "A", 34, C)
                rrect(d, cx - 160, y - 22, cx + 400, y + 22, 22, fill=GRIS)
                rrect(d, cx - 160, y - 22, cx - 160 + 560 * v * f + 1, y + 22, 22, fill=col)
            text_c(d, cx, cy + 360, "cuánto se ofende el que regaló (esquema)", "SemiBold", 34, G)
    else:
        cc = c - 6.0
        base = cy + 200
        for k, (lab, v, col, txt) in enumerate([("SIN AVISO", 0.09, mix(C, G, 0.4), "9%"), ("CON \"PERMISO\"", 0.30, Y, "30%")]):
            x = cx - 180 + k * 360
            f = ease_out(prog(cc, 0.2 + k * 0.9, 1.0))
            hh = max(6, 1300 * v * f)
            rrect(d, x - 110, base - hh, x + 110, base, 14, fill=col)
            if f > 0.3:
                text_c(d, x, base - hh - 50, txt, "A", 70, col)
            text_fit(d, x, base + 55, lab, "A", 42, C, 330)
        d.line([S(cx - 380), S(base), S(cx + 380), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 340, "estudiantes que volvieron a regalar algo", "SemiBold", 34, G)

def vis_toddler(d, lt, cx, cy):
    """Bebé y títere: 3 momentos (recibe / da una encontrada / da una suya) con medidor de sonrisa. Ciclo 10 s."""
    c = lt % 10.0
    phase = min(2, int(c / 3.2))
    pc = c - phase * 3.2
    kx, mx = cx - 220, cx + 220
    smiles = [0.25, 0.65, 1.0]
    labels = ["RECIBE GALLETITAS", "DA UNA QUE ENCONTRÓ", "DA UNA SUYA"]
    sm = lerp(smiles[phase - 1] if phase else 0.0, smiles[phase], ease_out(prog(pc, 1.2, 0.6)))
    kid_face(d, kx, cy - 120, 110, sm)
    d.pieslice([S(kx - 130), S(cy - 10), S(kx + 130), S(cy + 250)], 180, 360, fill=BLUE)
    monkey(d, mx, cy - 110, 230, mouth=(0.5 + 0.5 * math.sin(c * 14)) if (phase > 0 and pc > 1.0) else 0.0)
    rrect(d, mx - 120, cy + 10, mx + 120, cy + 120, 30, fill=BROWN)
    # galletitas
    if phase == 0:
        q = ease_out(prog(pc, 0.3, 0.8))
        for k in range(3):
            cookie(d, lerp(cx, kx - 40 + k * 40, q), lerp(cy - 360, cy + 40, q), 26)
    else:
        q = ease_in_out(prog(pc, 0.3, 0.8))
        cookie(d, lerp(kx + 60, mx, q), cy + 30 - math.sin(math.pi * q) * 120, 28)
        if phase == 2:
            for k in range(2):
                cookie(d, kx - 50 + k * 40, cy + 40, 26)
    text_c(d, cx, cy + 210, labels[phase], "A", 48, Y if phase else C)
    # medidor de sonrisa
    rrect(d, cx - 300, cy + 280, cx + 300, cy + 320, 20, fill=GRIS)
    rrect(d, cx - 300, cy + 280, cx - 300 + 600 * sm + 1, cy + 320, 20, fill=lerp_col(G, GREEN, sm))
    text_c(d, cx, cy + 370, "felicidad en la cara (puntuada por observadores)", "SemiBold", 32, G)

# ---------- capítulos ----------
CH = [
    (1, "LO CARO NO SUMA", vis_price, "Flynn y Adams, J. of Experimental Social Psychology (2009) · Stanford", [
        ("¿MÁS CARO, MÁS AMOR?", "creés que el precio muestra cuánto querés"),
        ("ANILLOS DE COMPROMISO", "encuestaron a parejas recién comprometidas"),
        ("ELLOS: CUANTO MÁS CARO...", "...más lo iban a valorar, creían"),
        ("ELLAS: LO VALORARON IGUAL", "costar más no las hizo más agradecidas"),
        ("232 REGALOS DE CUMPLE", "mismo resultado con regalos reales"),
        ("¿UN CD O UN IPOD?", "el que recibía lo agradecía igual"),
        ("EL TRUCO PARA ACERTAR", "gastá en lo que necesita, no en impresionar"),
    ]),
    (2, "LO PRÁCTICO GANA", vis_map, "Baskin, Wakslak, Trope y Novemsky, J. of Consumer Research (2014) · Yale", [
        ("¿LINDO O PRÁCTICO?", "al elegir, pensás en lo que deslumbra"),
        ("9 ESTUDIOS", "8 en clase y 1 con amigos que se regalaban"),
        ("UN VALE PARA CENAR", "para alguien que ama la comida italiana"),
        ("EL QUE DA: EL TOP, LEJOS", "elige el restaurante mejor, a 1 hora"),
        ("EL QUE RECIBE: EL CERCANO", "prefiere uno más simple, a 5 minutos"),
        ("ÉL LO TIENE QUE USAR", "piensa en el día a día: tiempo y esfuerzo"),
        ("EL TRUCO PARA ACERTAR", "preguntate: ¿lo va a poder usar fácil?"),
    ]),
    (3, "UNA SALIDA ACERCA MÁS", vis_concert, "Chan y Mogilner, J. of Consumer Research (2017) · U. de Toronto", [
        ("¿UNA COSA O UN PLAN?", "un objeto, o algo para vivir"),
        ("4 ESTUDIOS", "midieron cómo quedaba el vínculo después"),
        ("GANÓ LA EXPERIENCIA", "el que recibe se siente más cerca del que regala"),
        ("¿POR QUÉ? LA EMOCIÓN", "vivir algo emociona más que tener algo"),
        ("PERO REGALAMOS COSAS", "el 78% dijo que su último regalo fue un objeto"),
        ("UNA COSA CON EMOCIÓN", "una foto enmarcada también sumó"),
        ("EL TRUCO PARA ACERTAR", "regalá un plan: entradas, una clase, una cena"),
    ]),
    (4, "PASARLO A OTRO ESTÁ BIEN", vis_regift, "Adams, Flynn y Norton, Psychological Science (2012)", [
        ("¿TE REGALARON ALGO FEO?", "y te da culpa pasárselo a otra persona"),
        ("CREÉS QUE SE OFENDERÍA", "el que te lo dio, si se entera"),
        ("SE OFENDE MUCHO MENOS", "de lo que imaginaban los que lo recibieron"),
        ("PEOR ES TIRARLO", "para el que regala, tirarlo ofende más"),
        ("PARA ÉL YA ES TUYO", "siente que podés hacer lo que quieras"),
        ("CON \"PERMISO\": 30%", "lo pasó a otro, contra 9% sin el aviso"),
        ("EL TRUCO PARA ACERTAR", "decí: \"si no te sirve, pasáselo a otro\""),
    ]),
    (5, "DAR TE HACE FELIZ A VOS", vis_toddler, "Aknin, Hamlin y Dunn, PLoS ONE (2012)", [
        ("¿QUIÉN DISFRUTA MÁS?", "¿el que recibe el regalo o el que lo da?"),
        ("BEBÉS DE CASI 2 AÑOS", "20 nenes de unos 23 meses y un títere"),
        ("PRIMERO RECIBEN", "galletitas para ellos solos"),
        ("DESPUÉS LE DAN AL TÍTERE", "y sonrieron más que al recibir"),
        ("SI ERA SUYA, MÁS FELICES", "dar una galletita propia los alegró aún más"),
        ("ANTES DE LOS 2 AÑOS", "la alegría de dar ya aparece"),
        ("EL TRUCO PARA ACERTAR", "regalá pensando en el otro: te alegra a vos"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_m(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'secreto n de 5'."""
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
            slide_fit(d, lt, 0.8, 960, 820, f"secreto {n} de 5", 44, G, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LOS 5 SECRETOS", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL FUE TU MEJOR REGALO?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios: ¿una cosa o una salida?", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a quien todavía no compró lo de Reyes", 40, G, 1500)
    else:
        l3 = lt - 6.0
        e = back(prog(l3, 0, 0.35))
        if e > 0.02: warning(d, 960, 330, 260 * e)
        pop_fit(d, l3, 0.2, 960, 640, "NO DIGAS QUE NO TE AVISÉ", 140, Y, 1700)

SCENES_EP = [(0, CH_T0, intro)]
for k, (n, title, vis, src, beats) in enumerate(CH):
    SCENES_EP.append(chapter_m(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.0, "pop", -0.4); ev(0.1, "pop"); ev(0.2, "pop", 0.4); ev(0.3, "pop", -0.3); ev(0.8, "tap"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def vend(k): return CH_T0 + k * CH_DUR + CH_DUR
def cycles(k, period=10.0):
    v = CH_T0 + k * CH_DUR + 3.0
    return [v + c * period for c in range(3) if v + c * period + 7 < vend(k)]
# 1 precio: etiquetas (click + tick), "el precio no suma" (stamp)
for tb in cycles(0):
    for k in range(3): ev(tb + k * 2.6, "click", -0.4); ev(tb + k * 2.6 + 0.3, "tick", 0.3)
    ev(tb + 8.0, "stamp")
# 2 mapa: pasos (tick), check (ding) dos veces
for tb in cycles(1):
    for half in (0, 5.0):
        for k in range(5): ev(tb + half + 0.6 + k * 0.36, "tick", -0.2 + k * 0.1)
        ev(tb + half + 2.6, "ding", 0.3)
# 3 recital: tapa (rustle), entrada (whoosh), corazones (pop), cuadraditos (tick), 78% (thump)
for tb in cycles(2):
    ev(tb + 0.4, "rustle"); ev(tb + 0.8, "swipe", 0.2); ev(tb + 1.2, "shimmer", 0.3)
    for k in range(5): ev(tb + 2.6 + k * 0.4, "pop", (k - 2) * 0.2)
    for k in range(6): ev(tb + 6.2 + k * 0.23, "tick")
    ev(tb + 7.6, "thump")
# 4 re-regalo: pases (whoosh), barras (tap), 9% / 30% (pop / stamp)
for tb in cycles(3):
    ev(tb + 0.3, "swipe", -0.3); ev(tb + 2.0, "swipe", 0.3)
    ev(tb + 3.4, "tap", -0.3); ev(tb + 4.2, "tap", 0.3)
    ev(tb + 6.2, "pop", -0.4); ev(tb + 7.1, "stamp", 0.4)
# 5 bebé: galletitas (pop), ñam del títere (tap), sonrisa (shimmer)
for tb in cycles(4):
    for k in range(3): ev(tb + 0.4 + k * 0.15, "pop", -0.3)
    ev(tb + 1.3, "ding", -0.3)
    for ph in (1, 2):
        b = tb + ph * 3.2
        ev(b + 0.3, "swipe", 0.2); ev(b + 1.0, "tap", 0.4); ev(b + 1.2, "tap", 0.4); ev(b + 1.3, "shimmer", -0.3)
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
