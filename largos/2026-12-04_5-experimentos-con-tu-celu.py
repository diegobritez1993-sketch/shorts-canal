"""Video largo #5: 5 experimentos que muestran lo que tu celu te hace sin que te des cuenta. 3:00, 16:9.
Pilar: Cómo te enganchan las apps. Profundiza Shorts #64, #52, #60, #72, #76 con ángulo nuevo: "experimentos"
(el largo #1 fue sobre los trucos de diseño de las apps; este es sobre lo que se midió en la gente).
Datos re-verificados el 04/12/2026:
 1 Toques: dscout, "Mobile Touches" 2016 (dscout People Nerds; Network World 07/07/2016): 94 usuarios de Android,
   5 días; 2.617 toques por día en promedio; 10% que más usa: 5.427; 76 sesiones por día; 87% lo usó entre las 0 y
   las 5 AM; 66% subestimó su uso.
 2 Brain drain: Ward et al., J. Assoc. Consumer Research 2017 (UT News 26/06/2017): casi 800 personas; celu en
   silencio en la mesa, bolsillo/mochila u otra pieza; otra pieza rindió significativamente mejor que la mesa;
   prendido/apagado y boca arriba/abajo no importó. Réplica preregistrada, Acta Psychologica oct. 2022 (PubMed
   36007374): "no se replicó".
 3 Contagio emocional: Kramer, Guillory y Hancock, PNAS 2014 (Cornell Chronicle 10/06/2014): 689.003 usuarios al
   azar, 1 semana (enero 2012); menos posts positivos → más palabras negativas, y al revés.
 4 Predeterminados: Johnson y Goldstein, Science 2003 (AMA Journal of Ethics 2005): 161 personas; 42% si había que
   marcar (opt-in) vs. 82% si ya venía marcado (opt-out). Google pagó a Apple US$ 20.000 millones en 2022 por ser el
   buscador predeterminado de Safari (documentos del juicio, Bloomberg / MacRumors 01/05/2024).
 5 Avisos en paquetes: Fitz, Kushlev, ... Ariely, Computers in Human Behavior 2019 (resumen de los autores,
   Springer Nature Communities): más de 200 personas en India, 2 semanas, 4 grupos; 3 paquetes (9, 15, 21 h): más
   felices, productivos, atentos, menos estrés y menos desbloqueos; cada hora: casi igual; sin avisos: más ansiosos.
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
def face(d, cx, cy, r, mood, col):
    """Carita: mood 1 = feliz, -1 = triste."""
    circle(d, cx, cy, r, fill=col)
    circle(d, cx - r * 0.35, cy - r * 0.2, r * 0.12, fill=K)
    circle(d, cx + r * 0.35, cy - r * 0.2, r * 0.12, fill=K)
    if mood > 0:
        d.arc([S(cx - r * 0.5), S(cy - r * 0.2), S(cx + r * 0.5), S(cy + r * 0.6)], 20, 160, fill=K, width=SI(max(3, r * 0.12)))
    else:
        d.arc([S(cx - r * 0.5), S(cy + r * 0.25), S(cx + r * 0.5), S(cy + r * 0.95)], 200, 340, fill=K, width=SI(max(3, r * 0.12)))

def finger(d, cx, cy, s, col=C):
    rrect(d, cx - s * 0.14, cy, cx + s * 0.14, cy + s * 0.9, s * 0.14, fill=col)
    rrect(d, cx - s * 0.1, cy + s * 0.55, cx + s * 0.55, cy + s * 1.15, s * 0.2, fill=col)

def checkbox(d, cx, cy, s, checked, p=1.0, col=Y):
    rrect(d, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, s * 0.15, fill=K2, outline=C, width=8)
    if checked and p > 0:
        a = (cx - s * 0.28, cy); b = (cx - s * 0.06, cy + s * 0.22); c = (cx + s * 0.3, cy - s * 0.25)
        if p < 0.5:
            q = p / 0.5
            d.line([S(a[0]), S(a[1]), S(lerp(a[0], b[0], q)), S(lerp(a[1], b[1], q))], fill=col, width=SI(14))
        else:
            q = (p - 0.5) / 0.5
            d.line([S(a[0]), S(a[1]), S(b[0]), S(b[1]), S(lerp(b[0], c[0], q)), S(lerp(b[1], c[1], q))], fill=col, width=SI(14), joint="curve")

def brainbar(d, cx, cy, level, col, lab):
    """Medidor vertical de 'cabeza disponible'."""
    rrect(d, cx - 55, cy - 220, cx + 55, cy + 40, 22, outline=C, width=8)
    if level > 0.02:
        rrect(d, cx - 38, cy + 23 - 226 * level, cx + 38, cy + 23, 14, fill=col)
    text_c(d, cx, cy + 100, lab, "A", 40, C)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.35))
        if e > 0.02:
            buzz = 1.0 if (0.9 < t < 1.8 or 2.6 < t < 3.4) else 0.0
            phone(d, 960, 230, 140 * e, 250 * e, buzz=buzz, t=t, outline=Y)
        pop_fit(d, t, 0.2, 960, 520, "¿TU CELU TE MANEJA?", 140, C, 1750)
        slide_fit(d, t, 0.7, 960, 650, "no es una opinión: lo midieron con experimentos", 52, C, 1500)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 600 * sc + sx, 860 - 80 * sc + sy, 960 + 600 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 857 + sy, "Y CASI NADIE SE DA CUENTA", "A", 104, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 EXPERIMENTOS QUE MUESTRAN", 120, C, 1700)
        pop_fit(d, lt, 0.35, 960, 510, "LO QUE TU CELU TE HACE", 120, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                rrect(d, cx - 55 * p, 720 - 95 * p, cx + 55 * p, 720 + 95 * p, 20 * p, fill=K2, outline=Y, width=6)
                text_c(d, cx, 718, str(k + 1), "A", 70, Y, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 900, "cada uno con su estudio · y al final de cada uno, el truco", 44, C, 1600)

# ---------- visuales ----------
def vis_touch(d, lt, cx, cy):
    """Dedo que toca el celu con ondas + contador que sube a 2.617; después barras 2.617 vs 5.427. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        phone(d, cx - 160, cy - 60, 260, 470, t=lt)
        tap_t = (lt * 2.2) % 1.0
        fx, fy = cx - 160 + 50 * math.sin(lt * 1.7), cy - 80 + 60 * math.cos(lt * 1.3)
        for k in range(2):
            r = 20 + ((tap_t + k * 0.5) % 1.0) * 90
            circle(d, fx, fy, r, outline=mix(K, Y, 1 - (r - 20) / 90), width=6)
        finger(d, fx + 10, fy + 10 - 20 * (1 - tap_t), 180)
        n = int(2617 * ease_out(prog(c, 0.2, 4.5)))
        text_c(d, cx + 230, cy - 120, fmt_num(n), "A", 120, Y)
        text_c(d, cx + 230, cy - 20, "TOQUES", "A", 52, C)
        text_c(d, cx + 230, cy + 40, "por día", "SemiBold", 40, G)
        text_c(d, cx, cy + 330, "cada toque, deslizada y clic, contado", "SemiBold", 40, G)
    else:
        cc = c - 5.5
        data = [("PROMEDIO", 2617, Y), ("EL 10% QUE MÁS", 5427, R)]
        base = cy + 180
        for k, (lab, v, col) in enumerate(data):
            x = cx - 170 + k * 340
            f = ease_out(prog(cc, 0.2 + k * 0.6, 1.0))
            hh = 470 * v / 5427 * f
            if hh > 4:
                rrect(d, x - 100, base - hh, x + 100, base, 16, fill=col)
            if f > 0.05:
                text_c(d, x, base - hh - 50, fmt_num(v * f), "A", 66, col)
            text_c(d, x, base + 50, lab, "A", 40, C)
        d.line([S(cx - 360), S(base), S(cx + 360), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 330, "toques por día · 94 personas, 5 días", "SemiBold", 40, G)

def vis_drain(d, lt, cx, cy):
    """Tres lugares para el celu (mesa, bolsillo, otra pieza) con medidores de cabeza libre. Ciclo 10 s."""
    c = lt % 10.0
    spots = [("MESA", 0.45, R), ("BOLSILLO", 0.62, Y), ("OTRA PIEZA", 0.82, GREEN)]
    for k, (lab, lvl, col) in enumerate(spots):
        x = cx - 270 + k * 270
        p = back(prog(c, 0.2 + k * 0.4, 0.3))
        if p < 0.02:
            continue
        y = cy - 230
        if k == 0:      # mesa con celu boca abajo
            rrect(d, x - 100, y + 40, x + 100, y + 60, 6, fill=(110, 90, 70))
            rrect(d, x - 45 * p, y + 10, x + 45 * p, y + 38, 8, fill=K2, outline=C, width=5)
        elif k == 1:    # bolsillo/mochila
            rrect(d, x - 70 * p, y - 50 * p, x + 70 * p, y + 60 * p, 26, fill=(70, 80, 120))
            rrect(d, x - 30, y - 75, x + 30, y - 35, 12, fill=K2, outline=C, width=5)
        else:           # puerta: otra pieza
            rrect(d, x - 55 * p, y - 80 * p, x + 55 * p, y + 60, 8, fill=K2, outline=C, width=6)
            circle(d, x + 30 * p, y, 8, fill=Y)
        f = ease_out(prog(c, 2.0 + k * 0.5, 1.4))
        brainbar(d, x, cy + 120, lvl * f + 0.03 * math.sin(lt * 3 + k), col, lab)
    if c > 4.5:
        q = back(prog(c, 4.5, 0.3))
        px = cx + 270
        rrect(d, px - 140 * q, cy - 400 - 32 * q, px + 140 * q, cy - 400 + 32 * q, 32 * q, fill=GREEN)
        text_c(d, px, cy - 402, "RINDIÓ MEJOR", "A", 40, K, scale=q, bg=GREEN)
    text_c(d, cx, cy + 330, "esquema: \"cabeza libre\" según dónde estaba", "SemiBold", 36, G)

def vis_feed(d, lt, cx, cy):
    """Feed que sube con posts felices/tristes; se esconden los felices y la carita del usuario cambia. Ciclo 10 s."""
    c = lt % 10.0
    hide_happy = c < 5.0
    fx0, fx1 = cx - 380, cx + 20
    rrect(d, fx0 - 20, cy - 380, fx1 + 20, cy + 260, 30, outline=G, width=5)
    rnd = random.Random(3)
    moods = [rnd.choice((1, -1, 1, -1, 1)) for _ in range(12)]
    off = (lt * 90) % 160
    for k in range(12):
        y = cy - 330 + k * 160 - off
        if y < cy - 400 or y > cy + 260:
            continue
        m = moods[k]
        hidden = (m > 0) if hide_happy else (m < 0)
        top, bot = max(y, cy - 370), min(y + 130, cy + 250)
        if bot - top < 30:
            continue
        if hidden:
            rrect(d, fx0, top, fx1, bot, 18, fill=(30, 30, 30))
            d.line([S(fx0 + 30), S(top + 20), S(fx1 - 30), S(bot - 20)], fill=GRIS, width=SI(6))
        else:
            rrect(d, fx0, top, fx1, bot, 18, fill=K2)
            if y >= cy - 370 and y + 130 <= cy + 250:
                face(d, fx0 + 70, y + 65, 40, m, Y if m > 0 else BLUE)
                for j in range(2):
                    rrect(d, fx0 + 130, y + 40 + j * 36, fx1 - 40 - j * 80, y + 58 + j * 36, 9, fill=GRIS)
    # usuario
    lc = c if hide_happy else c - 5.0
    shift = ease_in_out(prog(lc, 1.0, 2.5))
    mood = -1 if hide_happy else 1
    col = mix(C, BLUE if hide_happy else Y, shift)
    face(d, cx + 250, cy - 120, 110, mood if shift > 0.5 else -mood, col)
    text_c(d, cx + 250, cy + 40, "VOS", "A", 52, C)
    text_c(d, cx + 250, cy + 120, "feed sin posts" , "SemiBold", 34, G)
    text_c(d, cx + 250, cy + 165, "felices" if hide_happy else "tristes", "SemiBold", 34, G)
    text_c(d, cx, cy + 330, "lo que ves en el feed se te pega", "SemiBold", 40, G)

def vis_default(d, lt, cx, cy):
    """Casilla sin marcar vs ya marcada, con donas 42% / 82%; después pila de billetes US$ 20.000 M. Ciclo 10 s."""
    # sincronizado con las ideas: casillas (0-16 s y 24+), plata (16-24 s)
    c = lt if lt < 16 else (6.0 + (lt - 16) if lt < 24 else lt - 24)
    if c < 6.0 or lt < 16:
        for k, (lab, checked, frac, col) in enumerate([("HAY QUE MARCAR", False, 0.42, R), ("YA VIENE MARCADO", True, 0.82, GREEN)]):
            x = cx - 200 + k * 400
            p = back(prog(c, 0.2 + k * 0.5, 0.3))
            if p < 0.02:
                continue
            checkbox(d, x, cy - 260, 110 * p, checked, prog(c, 0.6 + k * 0.5, 0.5))
            text_c(d, x, cy - 160, lab, "A", 38, C)
            f = frac * ease_out(prog(c, 1.6 + k * 0.6, 1.3))
            donut(d, x, cy + 60, 150, f, f"{int(round(f * 100))}%", col)
        text_c(d, cx, cy + 330, "aceptaron donar órganos · 161 personas", "SemiBold", 40, G)
    else:
        cc = c - 6.0
        for k in range(8):
            p = back(prog(cc, 0.1 + k * 0.18, 0.25))
            if p > 0.02:
                y = cy + 120 - k * 44
                rrect(d, cx - 160 * p, y - 20, cx + 160 * p, y + 20, 8, fill=mix(GREEN, K, 0.25), outline=GREEN, width=4)
                circle(d, cx, y, 12 * p, outline=K, width=4)
        q = back(prog(cc, 1.8, 0.35))
        text_c(d, cx, cy - 330, "US$ 20.000 M", "A", 110, Y, scale=q)
        text_c(d, cx, cy + 210, "Google → Apple, solo en 2022", "SemiBold", 40, C)
        text_c(d, cx, cy + 330, "por ser el buscador que viene de fábrica", "SemiBold", 40, G)

def vis_batch(d, lt, cx, cy):
    """Línea del día 0-24 h: avisos que gotean todo el día, después se juntan en 3 paquetes (9, 15, 21). Ciclo 10 s."""
    # sincronizado con las ideas: goteo (0-8 s), paquetes (8 s en adelante)
    c = lt * 5.0 / 8.0 if lt < 8 else min(5.0 + (lt - 8), 9.9)
    x0, x1 = cx - 380, cx + 380
    ty = cy + 120
    d.line([S(x0), S(ty), S(x1), S(ty)], fill=C, width=SI(6))
    for h in (0, 6, 12, 18, 24):
        x = lerp(x0, x1, h / 24)
        d.line([S(x), S(ty - 12), S(x), S(ty + 12)], fill=C, width=SI(4))
        text_c(d, x, ty + 50, f"{h} h", "SemiBold", 30, G)
    rnd = random.Random(5)
    hours = sorted(rnd.uniform(7, 23.5) for _ in range(26))
    targets = [9 if h < 12 else 15 if h < 18 else 21 for h in hours]
    gather = ease_in_out(prog(c, 5.0, 1.5)) if c >= 5.0 else 0.0
    if c < 5.0:
        shown = int(len(hours) * prog(c, 0.1, 4.0))
    else:
        shown = len(hours)
    counts = {9: 0, 15: 0, 21: 0}
    for k in range(shown):
        h = lerp(hours[k], targets[k], gather)
        stack = counts[targets[k]]; counts[targets[k]] += 1
        x = lerp(x0, x1, h / 24)
        y = lerp(ty - 60 - (k % 3) * 46, ty - 40 - stack * 19, gather)
        circle(d, x, y, 13 if gather > 0.5 else 17, fill=R if gather < 0.5 else Y)
    if c < 5.0:
        bell(d, cx - 230, cy - 250, 150, R)
        sx, _ = shake(lt, 0, 10, 6)
        text_c(d, cx + 150, cy - 280, "A CADA RATO", "A", 64, R)
        text_c(d, cx + 150, cy - 200, "un aviso, otro, otro...", "SemiBold", 38, G)
    else:
        for h in (9, 15, 21):
            p = back(prog(c, 6.6 + (h - 9) / 12 * 0.6, 0.3))
            if p > 0.02:
                x = lerp(x0, x1, h / 24)
                bell(d, x, cy - 330, 110 * p, Y)
                text_c(d, x, cy - 215, f"{h} H", "A", 44, Y, scale=p)
    text_c(d, cx, cy + 330, "goteo todo el día vs. 3 paquetes", "SemiBold", 40, G)

# ---------- capítulos ----------
CH = [
    (1, "LO TOCÁS 2.617 VECES", vis_touch, "dscout, \"Mobile Touches\" (2016) · vía Network World", [
        ("¿CUÁNTAS VECES LO TOCÁS?", "pensá un número antes de seguir mirando"),
        ("94 PERSONAS, 5 DÍAS", "una app contó cada toque, deslizada y clic"),
        ("2.617 TOQUES POR DÍA", "en promedio, en celulares Android"),
        ("LOS QUE MÁS: 5.427", "el 10% que más lo usa: el doble"),
        ("76 VECES LO AGARRÁS", "sesiones por día, en promedio"),
        ("87%: DE MADRUGADA", "lo usó al menos una vez entre las 0 y las 5"),
        ("EL TRUCO PARA FRENAR", "mirá tu tiempo de pantalla: 2 de cada 3 le erran"),
    ]),
    (2, "CERCA, TE BAJA LA CABEZA", vis_drain, "Ward y otros, Univ. de Texas (2017) · réplica: Acta Psychologica (2022)", [
        ("¿EL CELU EN LA MESA?", "aunque esté en silencio y boca abajo"),
        ("CASI 800 PERSONAS", "pruebas de memoria y de concentración"),
        ("¿DÓNDE ESTABA EL CELU?", "en la mesa, en el bolsillo o en otra pieza"),
        ("OTRA PIEZA: RINDIÓ MEJOR", "bastante más que los que lo tenían en la mesa"),
        ("APAGADO, IGUAL DISTRAE", "prendido o apagado, boca arriba o abajo: igual"),
        ("OJO: LA CIENCIA LO DISCUTE", "una réplica de 2022 no encontró el efecto"),
        ("EL TRUCO PARA FRENAR", "para estudiar o trabajar, dejalo en otra pieza"),
    ]),
    (3, "TU FEED TE CONTAGIA", vis_feed, "Kramer, Guillory y Hancock, PNAS (2014) · Cornell Chronicle", [
        ("¿EL FEED TE CAMBIA EL HUMOR?", "una red social lo probó con sus usuarios"),
        ("689.003 USUARIOS", "elegidos al azar, en enero de 2012"),
        ("UNA SEMANA TOCADA", "les escondieron posts felices o posts tristes"),
        ("MENOS ALEGRÍA EN EL FEED", "y ellos escribían con más palabras negativas"),
        ("Y AL REVÉS TAMBIÉN", "menos tristeza en el feed, más palabras positivas"),
        ("EFECTO CHICO, ESCALA ENORME", "el único permiso: las condiciones de uso"),
        ("EL TRUCO PARA FRENAR", "fijate cómo te deja el feed: si salís peor, cerralo"),
    ]),
    (4, "LO QUE VIENE DE FÁBRICA", vis_default, "Johnson y Goldstein, Science (2003) · documentos del juicio vs. Google (2024)", [
        ("¿CAMBIASTE ALGÚN AJUSTE?", "casi todos dejamos todo como viene"),
        ("UNA PREGUNTA, 2 FORMAS", "161 personas: ¿donarías tus órganos?"),
        ("SI HAY QUE MARCAR: 42%", "aceptaron cuando tenían que tildar el \"sí\""),
        ("SI YA VIENE MARCADO: 82%", "casi el doble, solo por cómo se preguntó"),
        ("US$ 20.000 MILLONES", "lo que Google le pagó a Apple solo en 2022"),
        ("¿PARA QUÉ TANTA PLATA?", "para ser el buscador que viene de fábrica"),
        ("EL TRUCO PARA FRENAR", "app nueva: revisá avisos, ubicación y autoplay"),
    ]),
    (5, "AVISOS EN 3 PAQUETES", vis_batch, "Fitz, Kushlev, Ariely y otros, Computers in Human Behavior (2019)", [
        ("¿Y SI TE AVISARA 3 VECES?", "en vez de a cada rato, todo el día"),
        ("MÁS DE 200 PERSONAS", "en India, 2 semanas, 4 grupos al azar"),
        ("A LAS 9, A LAS 15 Y A LAS 21", "todos los avisos juntos, en 3 paquetes"),
        ("MÁS FELICES, MENOS ESTRÉS", "más atentos, más productivos, menos desbloqueos"),
        ("CADA HORA: CASI NADA", "apenas cambió respecto de lo normal"),
        ("CERO AVISOS: MÁS ANSIOSOS", "ni goteo ni apagón: el punto está en el medio"),
        ("EL TRUCO PARA FRENAR", "activá el resumen de avisos; que pase tu gente"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_exp(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'experimento n de 5' y el número entra con un 'clic' de laboratorio."""
    _t0, _t1, base = chapter(n, title, beats, vis, src, t0, dur)
    def fn(d, t):
        lt = t - t0
        if lt < 3.0:
            p = prog(lt, 0.0, 0.25)
            if p > 0:
                sc = lerp(0.3, 1.0, back(p))
                rrect(d, 960 - 230 * sc, 420 - 190 * sc, 960 + 230 * sc, 420 + 190 * sc, 40 * sc, outline=Y, width=10)
                text_c(d, 960, 420, f"#{n}", "A", 280, Y, scale=sc)
            pop_fit(d, lt, 0.45, 960, 720, title, 130, C, 1700)
            slide_fit(d, lt, 0.8, 960, 840, f"experimento {n} de 5", 44, G, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LOS 5 EXPERIMENTOS", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL TE SORPRENDIÓ MÁS?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios con el número", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a alguien que no suelta el celu", 40, G, 1500)
    else:
        l3 = lt - 6.0
        e = back(prog(l3, 0, 0.35))
        if e > 0.02: warning(d, 960, 330, 260 * e)
        pop_fit(d, l3, 0.2, 960, 640, "NO DIGAS QUE NO TE AVISÉ", 140, Y, 1700)

SCENES_EP = [(0, CH_T0, intro)]
for k, (n, title, vis, src, beats) in enumerate(CH):
    SCENES_EP.append(chapter_exp(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.0, "pop"); ev(0.2, "pop", -0.3); ev(0.7, "tap"); ev(0.9, "buzz"); ev(2.6, "buzz"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def vend(k): return CH_T0 + k * CH_DUR + CH_DUR
# 1 toques: taps rítmicos mientras cuenta, barras con tick + thump
v = CH_T0 + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 8 < vend(0):
        for k in range(10): ev(tb + 0.3 + k * 0.45, "tap", 0.3 * math.sin(k))
        for k in range(2): ev(tb + 5.7 + k * 0.6, "tick", (k - 0.5) * 0.6)
        ev(tb + 7.0, "thump")
# 2 brain drain: apariciones, medidores (tick), sello
v = CH_T0 + CH_DUR + 3.0
for c in range(3):
    tb = v + c * 10
    if tb + 5 < vend(1):
        for k in range(3): ev(tb + 0.2 + k * 0.4, "pop", (k - 1) * 0.5)
        for k in range(3): ev(tb + 2.0 + k * 0.5, "tick", (k - 1) * 0.5)
        ev(tb + 4.5, "stamp")
# 3 feed: swipe del feed y cambio de cara
v = CH_T0 + 2 * CH_DUR + 3.0
for c in range(6):
    tb = v + c * 5
    if tb + 3 < vend(2):
        ev(tb + 0.1, "swipe", -0.4); ev(tb + 2.2, "rustle", -0.3); ev(tb + 3.4, "tick", 0.4)
# 4 predeterminado: casillas (pop/toggle) y donas (thump) a los 0 y 24 s; billetes (rustle) a los 16 s
v = CH_T0 + 3 * CH_DUR + 3.0
for tb in (v, v + 24):
    ev(tb + 0.2, "pop", -0.4); ev(tb + 0.7, "pop", 0.4); ev(tb + 1.1, "toggle", 0.4)
    if tb + 3.5 < vend(3): ev(tb + 2.9, "thump", -0.4); ev(tb + 3.5, "thump", 0.4)
for k in range(8): ev(v + 16.1 + k * 0.18, "rustle", (k - 3.5) * 0.15)
ev(v + 17.8, "stamp")
# 5 avisos: buzz/ding que gotean (0-7 s), se juntan (whoosh) y 3 campanas
v = CH_T0 + 4 * CH_DUR + 3.0
for k in range(12): ev(v + 0.4 + k * 0.55, "buzz" if k % 2 else "ding", 0.5 * math.sin(k * 2))
ev(v + 8.0, "whoosh")
for k in range(3): ev(v + 9.6 + k * 0.3, "shimmer", (k - 1) * 0.6)
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
