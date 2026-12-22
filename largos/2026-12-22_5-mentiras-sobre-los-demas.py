"""Video largo #10: 5 mentiras que te dice tu cabeza sobre los demás. 3:00, 16:9.
Pilar: Mente y emociones (vínculos). Profundiza Shorts #10, #18, #79, #63, #67 con ángulo nuevo:
"lo que creés que piensan los demás vs. lo que piensan de verdad" (el #2 era caja de herramientas para calmarse,
el #3 trampas del cerebro sin lo social).
Datos verificados el 22/12/2026:
 1 Efecto foco: Gilovich, Medvec y Savitsky, Cornell, JPSP 2000 (Psychology Today jun. 2022): remera vergonzosa
   (Barry Manilow); creían que la notaría la mitad; la notó el 23%.
 2 Brecha del agrado: Boothby, Cooney, Sandstrom y Clark, Psychological Science 2018 (Yale News 04/09/2018 + paper):
   5 estudios; laboratorio, residencia de 1.er año y público general; charlas de ~2 a 45 min, la brecha en todas;
   mayor en los más tímidos; en la residencia siguió significativa hasta febrero (~5 meses), en mayo ya no.
 3 Pedir ayuda: Flynn y Lake, JPSP 2008 (Stanford GSB 01/07/2008; Bohns 2016): acompañar al gimnasio, creían
   que tendrían que pedirle a 7,2 personas para un sí; bastaron 2,3; pedir directo funciona mejor que indirectas.
 4 Escribirle a alguien: Liu, Rim, Min y Min, JPSP 2022 (APA 11/07/2022): más de 5.900 personas; notita o notita
   + regalito a alguien con quien no hablaban hace tiempo; subestimaron significativamente cuánto lo valoraría;
   más subestimación cuanto más sorpresa y vínculo más flojo. Barras = esquema ilustrativo (sin cifras).
 5 Hablar con desconocidos: Epley y Schroeder, J. Exp. Psychol.: General 2014 (Chicago Booth 17/07/2014;
   BPS Research Digest): 9 experimentos, viajeros de tren y colectivo en Chicago; creían que charlar sería peor;
   fue la experiencia más positiva, mejor que el silencio; creían que más de la mitad los rechazaría; en los
   primeros estudios no le pasó a ninguno.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine_largo import *
import engine_largo as EL

DUR_TOTAL = 180.0
BLUE = (90, 170, 255)
GRIS = (60, 60, 60)
def SI(v): return int(round(S(v)))
def lerp_col(a, b, p): return mix(a, b, clamp(p))

# ---------- íconos propios ----------
def check(d, cx, cy, s, col=GREEN):
    d.line([S(cx - s * 0.5), S(cy), S(cx - s * 0.15), S(cy + s * 0.35), S(cx + s * 0.55), S(cy - s * 0.4)], fill=col, width=SI(s * 0.18), joint="curve")

def cross(d, cx, cy, s, col=R):
    for sg in (1, -1):
        d.line([S(cx - s * 0.45), S(cy - sg * s * 0.45), S(cx + s * 0.45), S(cy + sg * s * 0.45)], fill=col, width=SI(s * 0.18))

def eyes(d, cx, cy, s, look):
    """Dos ojitos; look -1..1 hacia dónde mira."""
    for sx in (-1, 1):
        circle(d, cx + sx * s * 0.28, cy, s * 0.2, fill=C)
        circle(d, cx + sx * s * 0.28 + look * s * 0.08, cy, s * 0.1, fill=K)

def thought(d, cx, cy, w, h, col=K2, outline=C):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, h * 0.45, fill=col, outline=outline, width=5)
    circle(d, cx - w * 0.3, cy + h / 2 + 22, 14, fill=col, outline=outline, width=4)
    circle(d, cx - w * 0.38, cy + h / 2 + 50, 8, fill=col, outline=outline, width=3)

def chat_phone(d, cx, cy, w, h, msgs, t):
    """Celu con burbujas de chat. msgs: lista de (texto, lado, aparición 0..1)."""
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, w * 0.14, fill=K2, outline=C, width=8)
    y = cy - h / 2 + 90
    for txt, side, p in msgs:
        if p <= 0.02: continue
        e = back(p)
        bw = min(w - 70, 26 * len(txt) + 40)
        x0 = cx + w / 2 - 30 - bw if side == 1 else cx - w / 2 + 30
        col = Y if side == 1 else (70, 70, 70)
        ink = K if side == 1 else C
        rrect(d, x0, y, x0 + bw * e, y + 70, 30, fill=col)
        if e > 0.6:
            text_c(d, x0 + bw / 2, y + 33, txt, "Bold", 30, ink, bg=col)
        y += 95

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.4))
        if e > 0.02:
            person(d, 760, 260, 260 * e, C)
            thought(d, 1080, 200, 330 * e + 1, 120 * e + 1)
            if e > 0.8:
                text_c(d, 1080, 197, "¿LE CAÍ MAL?", "A", 54, R, bg=K2)
        pop_fit(d, t, 0.3, 960, 540, "¿Y SI LE CAÍSTE MEJOR DE LO QUE PENSÁS?", 110, C, 1750)
        slide_fit(d, t, 0.8, 960, 670, "tu cabeza te cuenta cosas de los demás... y muchas veces le erra", 50, C, 1600)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 620 * sc + sx, 860 - 80 * sc + sy, 960 + 620 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 857 + sy, "LA CIENCIA DICE OTRA COSA", "A", 104, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 MENTIRAS QUE TE DICE TU CABEZA", 120, C, 1750)
        pop_fit(d, lt, 0.35, 960, 510, "SOBRE LOS DEMÁS", 120, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                circle(d, cx, 720, 62 * p, fill=K2, outline=R, width=6)
                text_c(d, cx, 718, str(k + 1), "A", 70, Y, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 880, "cada una con su experimento · la n.º 5 te va a dar ganas de saludar", 44, C, 1600)

# ---------- visuales ----------
def vis_spot(d, lt, cx, cy):
    """Foco sobre una persona mientras el público casi ni la mira; después barras CREÍA vs REAL. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        sx = cx + math.sin(lt * 0.9) * 40
        cone = mix(K, Y, 0.22)
        d.polygon([(S(sx - 30), S(cy - 360)), (S(sx + 30), S(cy - 360)), (S(sx + 170), S(cy + 40)), (S(sx - 170), S(cy + 40))], fill=cone)
        d.ellipse([S(sx - 170), S(cy + 10), S(sx + 170), S(cy + 70)], fill=cone)
        rrect(d, sx - 40, cy - 380, sx + 40, cy - 340, 10, fill=C)
        person(d, sx, cy - 60, 230, C)
        rrect(d, sx - 45, cy - 40, sx + 45, cy + 20, 8, fill=R)          # la remera
        text_c(d, sx, cy - 12, "!", "A", 46, C, bg=R)
        # público: solo 2 de 9 miran
        for k in range(9):
            x = cx - 400 + k * 100
            y = cy + 210
            col = mix(GRIS, C, 0.35)
            person(d, x, y, 110, col)
            mira = k in (2, 6) and c > 1.5
            look = (sx - x) / 400 if mira else (-1 if k % 2 else 1)
            eyes(d, x, y - 31, 26, clamp(look, -1, 1))
            if mira:
                circle(d, x, y - 100, 12, fill=Y)
        text_c(d, cx, cy + 340, "\"todos me están mirando\"", "SemiBold", 40, G)
    else:
        cc = c - 5.5
        base = cy + 190
        for k, (lab, v, col, txt) in enumerate([("CREÍA", 0.5, R, "CASI 50%"), ("REAL", 0.23, GREEN, "23%")]):
            x = cx - 170 + k * 340
            f = ease_out(prog(cc, 0.2 + k * 0.9, 1.0))
            hh = max(6, 820 * v * f)
            rrect(d, x - 110, base - hh, x + 110, base, 14, fill=col)
            if f > 0.3:
                text_c(d, x, base - hh - 50, txt, "A", 64, col)
            text_c(d, x, base + 55, lab, "A", 48, C)
        d.line([S(cx - 380), S(base), S(cx + 380), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 340, "compañeros que notaron la remera", "SemiBold", 40, G)

def vis_gap(d, lt, cx, cy):
    """Dos personas charlando con burbujas; después medidores CREÉS vs LE GUSTASTE con la brecha. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        person(d, cx - 250, cy + 60, 300, C)
        person(d, cx + 250, cy + 60, 300, BLUE)
        k = int(c / 0.9) % 2
        ph = (c % 0.9) / 0.9
        s = back(clamp(ph * 3))
        if s > 0.02:
            bubble(d, cx - 100 if k == 0 else cx + 100, cy - 170, 170 * s, C if k == 0 else BLUE)
        # pensamiento de la izquierda tras la charla
        if c > 2.6:
            p = back(prog(c, 2.6, 0.4))
            thought(d, cx - 230, cy - 330, 340 * p + 1, 100 * p + 1)
            if p > 0.8: text_c(d, cx - 230, cy - 333, "¿LE ABURRÍ?", "A", 46, R, bg=K2)
        if c > 3.4:
            heart(d, cx + 250, cy - 120 - (c - 3.4) * 60, 80 * back(prog(c, 3.4, 0.3)), R)
        text_c(d, cx, cy + 340, "una charla de 2 a 45 minutos", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        base = cy + 200
        vals = [("LO QUE CREÉS", 0.5, mix(C, G, 0.4)), ("LO QUE LE GUSTASTE", 0.78, GREEN)]
        tops = []
        for k, (lab, v, col) in enumerate(vals):
            x = cx - 190 + k * 380
            f = ease_out(prog(cc, 0.2 + k * 0.7, 1.0))
            hh = max(6, 520 * v * f)
            rrect(d, x - 100, base - hh, x + 100, base, 14, fill=col)
            text_fit(d, x, base + 55, lab, "A", 40, C, 360)
            tops.append(base - hh)
        if cc > 2.1:
            p = ease_out(prog(cc, 2.1, 0.5))
            y0, y1 = tops[0], tops[1]
            d.line([S(cx - 90), S(y0), S(cx + 90), S(y0)], fill=Y, width=SI(5))
            d.line([S(cx), S(y0), S(cx), S(lerp(y0, y1, p))], fill=Y, width=SI(8))
            pop_fit(d, cc, 2.3, cx, y1 - 70, "LA BRECHA", 60, Y, 400)
        text_c(d, cx, cy + 340, "esquema ilustrativo, sin cifras", "SemiBold", 36, G)

def vis_ask(d, lt, cx, cy):
    """Fila de desconocidos: lo que imaginás (7 pedidos) vs lo que pasó (2-3). Ciclo 10 s."""
    c = lt % 10.0
    imag = c < 5.0
    cc = c if imag else c - 5.0
    n = 7 if imag else 3
    text_c(d, cx, cy - 330, "LO QUE IMAGINÁS" if imag else "LO QUE PASÓ", "A", 64, R if imag else GREEN)
    step = 0.6 if imag else 1.2
    for k in range(7):
        x = cx - 360 + k * 120
        y = cy + 20
        active = k < n
        col = mix(GRIS, C, 0.5) if active else (35, 35, 35)
        person(d, x, y, 150, col)
        tk = 0.3 + k * step
        if active and cc > tk:
            p = back(prog(cc, tk, 0.3))
            yes = (k == n - 1)
            if imag and k == 6: yes = True
            if not imag: yes = (k == 2)
            circle(d, x, y - 140, 42 * p, fill=K2, outline=GREEN if yes else R, width=5)
            (check if yes else cross)(d, x, y - 140, 46 * p)
    # contador
    f = ease_out(prog(cc, 0.3, n * step))
    v = (7.2 if imag else 2.3) * f
    text_c(d, cx, cy + 220, f"{v:.1f} PEDIDOS".replace(".", ","), "A", 90, R if imag else GREEN)
    text_c(d, cx, cy + 340, "para conseguir un \"sí\"", "SemiBold", 40, G)

def vis_msg(d, lt, cx, cy):
    """Celu que manda '¡me acordé de vos!' y llega con corazones; después barras ilustrativas. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        msg = "¡hola! me acordé de vos"
        nch = int(len(msg) * clamp(c / 1.8))
        rrect(d, cx - 400, cy - 380, cx - 40, cy + 280, 50, fill=K2, outline=C, width=8)
        rrect(d, cx - 370, cy + 170, cx - 70, cy + 240, 30, fill=(50, 50, 50))
        text_l(d, cx - 350, cy + 205, msg[:nch] + ("|" if (c * 2) % 1 < 0.5 and c < 2.0 else ""), "SemiBold", 21, C)
        if c > 2.0:
            p = back(prog(c, 2.0, 0.3))
            rrect(d, cx - 360, cy - 300, cx - 360 + 280 * p, cy - 230, 30, fill=Y)
            if p > 0.6: text_c(d, cx - 220, cy - 265, "me acordé de vos", "Bold", 28, K, bg=Y)
        # vuelo
        if 2.2 < c < 3.2:
            q = (c - 2.2)
            x = lerp(cx - 40, cx + 40, q); y = cy - 260 - math.sin(q * math.pi) * 120
            d.polygon([(S(x - 30), S(y - 15)), (S(x + 30), S(y)), (S(x - 30), S(y + 15))], fill=Y)
        # el otro celu
        rrect(d, cx + 40, cy - 380, cx + 400, cy + 280, 50, fill=K2, outline=C, width=8)
        if c > 3.2:
            p = back(prog(c, 3.2, 0.3))
            rrect(d, cx + 70, cy - 300, cx + 70 + 280 * p, cy - 230, 30, fill=(70, 70, 70))
            if p > 0.6: text_c(d, cx + 210, cy - 265, "me acordé de vos", "Bold", 28, C, bg=(70, 70, 70))
            for k in range(4):
                hp = prog(c, 3.6 + k * 0.3, 1.2)
                if 0 < hp < 1:
                    heart(d, cx + 130 + k * 60, cy + 40 - hp * 150, 60, mix(R, K2, hp * 0.8))
            pop_fit(d, c, 3.9, cx + 220, cy + 150, "¡QUÉ LINDO!", 56, Y, 330, bg=K2)
        text_c(d, cx, cy + 350, "sin excusa, solo porque sí", "SemiBold", 40, G)
    else:
        cc = c - 6.0
        base = cy + 200
        vals = [("LO QUE CREÉS", 0.45, mix(C, G, 0.4)), ("LO QUE LO VALORA", 0.85, Y)]
        for k, (lab, v, col) in enumerate(vals):
            x = cx - 190 + k * 380
            f = ease_out(prog(cc, 0.2 + k * 0.7, 1.0))
            hh = max(6, 520 * v * f)
            rrect(d, x - 100, base - hh, x + 100, base, 14, fill=col)
            text_fit(d, x, base + 55, lab, "A", 40, C, 360)
            if k == 1 and f > 0.9:
                heart(d, x, base - hh - 70, 90 * back(prog(cc, 1.9, 0.3)), R)
        text_c(d, cx, cy + 340, "esquema ilustrativo, sin cifras", "SemiBold", 36, G)

def train(d, cx, cy, w, h, t):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 40, fill=(40, 70, 110))
    rrect(d, cx - w / 2 + 30, cy - h / 2 + 30, cx + w / 2 - 30, cy + h * 0.1, 20, fill=(20, 30, 45))
    for k in range(6):                                   # paisaje que pasa
        x = cx - w / 2 + 40 + ((k * 150 - t * 260) % (w - 80))
        d.line([S(x), S(cy - h / 2 + 40), S(x), S(cy + h * 0.1 - 10)], fill=(45, 60, 80), width=SI(10))
    for sg in (-1, 1):
        circle(d, cx + sg * w * 0.3, cy + h / 2 + 10, 34, fill=GRIS)

def vis_train(d, lt, cx, cy):
    """Vagón: dos pasajeros en silencio, después charlan y sube el ánimo; luego >50% vs 0 rechazos. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        bob = math.sin(lt * 9) * 4
        train(d, cx, cy - 60, 800, 460, lt)
        talk = c > 2.2
        for k, col in enumerate((C, BLUE)):
            x = cx - 130 + k * 260
            person(d, x, cy - 40 + bob, 230, col)
            eyes(d, x, cy - 104 + bob, 44, (1 if k == 0 else -1) if talk else 0)
        if not talk:
            text_c(d, cx, cy - 250, "· · ·", "A", 70, G, bg=(20, 30, 45))
        else:
            k = int((c - 2.2) / 0.8) % 2
            s = back(clamp(((c - 2.2) % 0.8) / 0.8 * 3))
            if s > 0.02:
                bubble(d, cx - 40 if k == 0 else cx + 40, cy - 240, 130 * s, C if k == 0 else BLUE)
        # ánimo
        f = ease_out(prog(c, 2.4, 2.5))
        rrect(d, cx - 300, cy + 260, cx + 300, cy + 310, 25, fill=GRIS)
        rrect(d, cx - 300, cy + 260, cx - 300 + 120 + 480 * f, cy + 310, 25, fill=lerp_col(R, GREEN, f))
        text_c(d, cx, cy + 360, "cómo la pasaron en el viaje", "SemiBold", 36, G)
    else:
        cc = c - 6.0
        p1 = back(prog(cc, 0.1, 0.3)); p2 = back(prog(cc, 1.2, 0.3))
        if p1 > 0.02:
            text_c(d, cx - 200, cy - 80, "+50%", "A", 170, R, scale=p1)
            text_c(d, cx - 200, cy + 70, "LOS IBA A", "A", 44, C)
            text_c(d, cx - 200, cy + 120, "RECHAZAR", "A", 44, C)
            text_c(d, cx - 200, cy + 190, "(lo que creían)", "SemiBold", 32, G)
        if cc > 0.9:
            q = ease_out(prog(cc, 0.9, 0.3))
            d.line([S(cx - 330), S(cy - 10), S(lerp(cx - 330, cx - 70, q)), S(cy - 150)], fill=R, width=SI(14))
        if p2 > 0.02:
            text_c(d, cx + 200, cy - 80, "0", "A", 200, GREEN, scale=p2)
            text_c(d, cx + 200, cy + 70, "RECHAZOS", "A", 44, C)
            text_c(d, cx + 200, cy + 120, "DE VERDAD", "A", 44, C)
            text_c(d, cx + 200, cy + 190, "(primeros estudios)", "SemiBold", 32, G)
        text_c(d, cx, cy + 340, "a los que charlaron con un desconocido", "SemiBold", 36, G)

# ---------- capítulos ----------
CH = [
    (1, "TODOS TE ESTÁN MIRANDO", vis_spot, "Gilovich, Medvec y Savitsky, Cornell, J. Pers. Soc. Psychol. (2000)", [
        ("¿TODOS TE MIRAN?", "el pelo, la mancha, lo que dijiste en clase..."),
        ("UNA REMERA VERGONZOSA", "un estudiante la tuvo que usar para entrar a clase"),
        ("¿CUÁNTOS LA NOTARON?", "él tenía que adivinarlo"),
        ("CREÍA: CASI LA MITAD", "estaba seguro de que todos se iban a dar cuenta"),
        ("LA NOTÓ EL 23%", "menos de 1 de cada 4 compañeros"),
        ("SE LLAMA EFECTO FOCO", "cada uno está pendiente de su propio foco"),
        ("EL TRUCO PARA FRENAR", "¿vos te acordarías de eso si le pasa a otro?"),
    ]),
    (2, "LE CAÍSTE MAL", vis_gap, "Boothby, Cooney, Sandstrom y Clark, Psychological Science (2018)", [
        ("¿LE CAÍSTE MAL?", "después de charlar, repasás todo lo que dijiste"),
        ("5 ESTUDIOS, MUCHAS CHARLAS", "desconocidos en el laboratorio, la calle y la facu"),
        ("LE GUSTASTE MÁS", "de lo que creías: le pasó a casi todos"),
        ("DE 2 A 45 MINUTOS", "en charlas cortas o largas, la brecha seguía"),
        ("MÁS EN LOS TÍMIDOS", "cuanto más tímido, más grande la brecha"),
        ("DURÓ MESES", "entre compañeros de residencia, unos 5 meses"),
        ("EL TRUCO PARA FRENAR", "no le creas al repaso mental: volvé a hablarle"),
    ]),
    (3, "VAN A DECIRTE QUE NO", vis_ask, "Flynn y Lake, J. Pers. Soc. Psychol. (2008)", [
        ("¿TE DA VERGÜENZA PEDIR?", "pensás que te van a decir que no"),
        ("UN FAVOR A DESCONOCIDOS", "que los acompañen unas cuadras hasta el gimnasio"),
        ("¿A CUÁNTOS HAY QUE PEDIR?", "para que uno solo diga que sí"),
        ("CREÍAN: A 7,2 PERSONAS", "pensaban que casi todos se iban a negar"),
        ("ALCANZÓ CON 2,3", "menos de un tercio de lo que creían"),
        ("DECIR QUE NO CUESTA", "te olvidás de lo incómodo que es negarse"),
        ("EL TRUCO PARA FRENAR", "pedilo directo, sin indirectas: funciona mejor"),
    ]),
    (4, "ES RARO ESCRIBIRLE", vis_msg, "Liu, Rim, Min y Min, J. Pers. Soc. Psychol. (2022) · APA", [
        ("¿HACE CUÁNTO NO HABLAN?", "ese amigo que quedó lejos y te da cosa escribirle"),
        ("MÁS DE 5.900 PERSONAS", "en varios experimentos publicados en 2022"),
        ("UNA NOTITA DE SORPRESA", "a alguien con quien no hablaban hace tiempo"),
        ("¿CUÁNTO LO VA A VALORAR?", "el que escribía tenía que adivinarlo"),
        ("MUCHO MÁS DE LO QUE CREÍAN", "los que escribieron se quedaron cortos"),
        ("MÁS SORPRESA, MÁS VALOR", "y más lo subestimaban con vínculos flojos"),
        ("EL TRUCO PARA FRENAR", "mandá un \"¡me acordé de vos!\": no hace falta excusa"),
    ]),
    (5, "NO QUIERE CHARLAR", vis_train, "Epley y Schroeder, J. Exp. Psychol.: General (2014) · Chicago Booth", [
        ("¿LE HABLÁS AL DE AL LADO?", "en el colectivo, en la fila, en la sala de espera"),
        ("VIAJEROS DE CHICAGO", "unos charlaban con un desconocido, otros no"),
        ("CREÍAN QUE IBA A SER FEO", "charlar parecía la peor opción del viaje"),
        ("FUE EL MEJOR VIAJE", "mucho mejor que ir en silencio"),
        ("TEMÍAN QUE LOS IGNOREN", "creían que más de la mitad los iba a rechazar"),
        ("NO LE PASÓ A NINGUNO", "de los que charlaron, en los primeros estudios"),
        ("EL TRUCO PARA FRENAR", "decí hola: el otro también cree que no querés"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_m(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'mentira n de 5' en rojo."""
    _t0, _t1, base = chapter(n, title, beats, vis, src, t0, dur)
    def fn(d, t):
        lt = t - t0
        if lt < 3.0:
            sx, sy = shake(lt, 0.25, 0.35, 18)
            p = prog(lt, 0.0, 0.22)
            if p > 0:
                sc = lerp(2.2, 1.0, ease_out(p))
                text_c(d, 960 + sx, 420 + sy, f"#{n}", "A", 300, Y, scale=sc)
            pop_fit(d, lt, 0.45, 960, 700, f"\"{title}\"", 130, C, 1700)
            slide_fit(d, lt, 0.8, 960, 820, f"mentira {n} de 5", 44, R, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LAS 5 MENTIRAS", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. \"{title}\"", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL TE DICE MÁS SEGUIDO?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios: ¿la 1, la 2... o todas?", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a ese amigo al que hace mucho no le escribís", 40, G, 1500)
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
ev(0.0, "pop"); ev(0.3, "pop", -0.3); ev(0.8, "tap"); ev(4.0, "stamp")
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
# 1 foco: 2 miradas (ding), barras (pop / thump)
for tb in cycles(0):
    ev(tb + 0.2, "click"); ev(tb + 1.5, "ding", -0.4); ev(tb + 1.55, "ding", 0.4)
    ev(tb + 5.7, "pop", -0.4); ev(tb + 6.6, "thump", 0.4)
# 2 brecha: burbujas (pop), corazón (shimmer), barras y brecha (stamp)
for tb in cycles(1):
    for k in range(3): ev(tb + k * 0.9, "pop", (-0.4, 0.4)[k % 2])
    ev(tb + 2.6, "thump", -0.4); ev(tb + 3.4, "shimmer", 0.4)
    ev(tb + 5.2, "tap", -0.4); ev(tb + 5.9, "tap", 0.4); ev(tb + 7.3, "stamp")
# 3 pedir: 7 cruces rápidos (tap) y 3 lentos con el sí (ding)
for tb in cycles(2):
    for k in range(7): ev(tb + 0.3 + k * 0.6, "tap" if k < 6 else "ding", (k - 3) * 0.15)
    for k in range(3): ev(tb + 5.3 + k * 1.2, "tap" if k < 2 else "ding", (k - 1) * 0.3)
# 4 mensaje: tipeo (tick), enviar (whoosh), llega (buzz), corazones (pop), barras
for tb in cycles(3):
    for k in range(6): ev(tb + 0.2 + k * 0.28, "tick", -0.4)
    ev(tb + 2.0, "swipe", -0.3); ev(tb + 3.2, "buzz", 0.4)
    for k in range(4): ev(tb + 3.6 + k * 0.3, "pop", 0.4)
    ev(tb + 6.2, "tap", -0.4); ev(tb + 6.9, "thump", 0.4)
# 5 tren: traqueteo suave (tick), charla (pop), +50% tachado (stamp), 0 (ding)
for tb in cycles(4):
    for k in range(4): ev(tb + k * 0.5, "tick")
    for k in range(4): ev(tb + 2.3 + k * 0.8, "pop", (-0.3, 0.3)[k % 2])
    ev(tb + 6.1, "thump", -0.4); ev(tb + 6.9, "stamp", -0.3); ev(tb + 7.2, "ding", 0.4)
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
