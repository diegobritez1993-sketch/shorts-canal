"""Video largo #9: 5 cosas que las apps confesaron (y no querían que sepas). 3:00, 16:9.
Pilar: Cómo te enganchan las apps. Profundiza Shorts #2, #96, #92, #88, #100 con un enfoque nuevo:
"lo que admitieron las propias empresas" (en entrevistas o en sus documentos internos).
El largo #1 era sobre trucos de diseño y el #5 sobre experimentos con la gente.
Datos re-verificados el 18/12/2026:
 1 Sean Parker (primer presidente de Facebook), entrevista con Axios, 09/11/2017: "How do we consume as much of your
   time and conscious attention as possible?", "a little dopamine hit every once in a while", "social-validation
   feedback loop", "exploiting a vulnerability in human psychology", "understood this consciously, and we did it anyway".
   Chamath Palihapitiya (ex vicepresidente de crecimiento), Stanford GSB (CNBC 11/12/2017): "tremendous guilt",
   "short-term, dopamine-driven feedback loops", sus hijos "aren't allowed to use" las redes.
 2 Washington Post 26/10/2021 (documentos de Frances Haugen; vía Nieman Lab y Boston.com): desde 2017 cada emoji de
   reacción (incl. enojo) valía 5 likes; 2019: científicos de datos vieron que los posts con "me enoja" traían más
   desinformación, toxicidad y noticias de baja calidad; enojo a 4 en 2018, a 1,5 en 2020 y a 0 en sept. 2020:
   menos desinformación, contenido "perturbador" y violencia gráfica; la actividad de los usuarios no cambió.
 3 WSJ "The Facebook Files" 14/09/2021 (vía Al Jazeera): diapositiva interna 2019 "We make body image issues worse for
   one in three teen girls"; "Social comparison is worse on Instagram". Meta (sept. 2021): es 1 de cada 3 de las
   chicas que YA tenían problemas con su imagen corporal; de ellas 22% dijo que mejora y 45,5% que no cambia.
 4 Reed Hastings (Netflix), Summit LA, Fast Company 06/11/2017: "we actually compete with sleep... And we're winning!".
   Exelmans y Van den Bulck, J. Clin. Sleep Med. 15/08/2017 (comunicado AASM 14/08/2017): 423 jóvenes de 18-25,
   más del 80% hace maratones; 98% más probabilidad de dormir mal; más activación mental antes de dormir.
 5 Documentos internos de TikTok, demanda de Kentucky (NPR 11/10/2024): 260 videos para formar el hábito; "en menos de
   35 minutos" un usuario promedio probablemente se engancha (investigadores de Kentucky); aviso predeterminado a los
   60 min; uso adolescente de ~108,5 a ~107 min por día; "Our goal is not to reduce the time spent"; éxito medido por
   "mejorar la confianza del público vía cobertura en medios".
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
def lerp_col(a, b, p): return mix(a, b, clamp(p))

# ---------- íconos propios ----------
def angry(d, cx, cy, r):
    circle(d, cx, cy, r, fill=R)
    ey = cy - r * 0.05
    for sx in (-1, 1):
        circle(d, cx + sx * r * 0.35, ey, r * 0.11, fill=K)
        d.line([S(cx + sx * r * 0.6), S(ey - r * 0.38), S(cx + sx * r * 0.15), S(ey - r * 0.18)], fill=K, width=SI(r * 0.1))
    d.arc([S(cx - r * 0.4), S(cy + r * 0.3), S(cx + r * 0.4), S(cy + r * 0.8)], 200, 340, fill=K, width=SI(r * 0.1))

def like(d, cx, cy, r):
    circle(d, cx, cy, r, fill=BLUE)
    # pulgar simple
    rrect(d, cx - r * 0.45, cy - r * 0.05, cx - r * 0.2, cy + r * 0.5, r * 0.06, fill=C)
    rrect(d, cx - r * 0.15, cy - r * 0.1, cx + r * 0.45, cy + r * 0.5, r * 0.12, fill=C)
    d.polygon([(S(cx - r * 0.15), S(cy - r * 0.05)), (S(cx + r * 0.05), S(cy - r * 0.55)), (S(cx + r * 0.2), S(cy - r * 0.5)),
               (S(cx + r * 0.15), S(cy - r * 0.08))], fill=C)

def coin(d, cx, cy, r, col=Y):
    d.ellipse([S(cx - r), S(cy - r * 0.38), S(cx + r), S(cy + r * 0.38)], fill=mix(col, K, 0.35))
    d.ellipse([S(cx - r), S(cy - r * 0.48), S(cx + r), S(cy + r * 0.28)], fill=col)

def doc(d, cx, cy, w, h):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 14, fill=C)
    d.polygon([(S(cx + w / 2 - 70), S(cy - h / 2)), (S(cx + w / 2), S(cy - h / 2 + 70)), (S(cx + w / 2 - 70), S(cy - h / 2 + 70))], fill=mix(C, K, 0.2))

def tv(d, cx, cy, w, h):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 20, fill=K2, outline=C, width=10)
    d.line([S(cx - 60), S(cy + h / 2 + 50), S(cx + 60), S(cy + h / 2 + 50)], fill=C, width=SI(10))
    d.line([S(cx), S(cy + h / 2), S(cx), S(cy + h / 2 + 50)], fill=C, width=SI(10))

def digital(d, cx, cy, txt, col=R):
    rrect(d, cx - 150, cy - 65, cx + 150, cy + 65, 18, fill=K2, outline=GRIS, width=6)
    text_c(d, cx, cy, txt, "A", 90, col, bg=K2)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        e = back(prog(t, 0.0, 0.4))
        if e > 0.02:
            doc(d, 960, 230, 210 * e + 1, 270 * e + 1)
            for k in range(4):
                q = prog(t, 0.6 + k * 0.15, 0.25)
                if q > 0:
                    yy = 170 + k * 45
                    rrect(d, 960 - 75, yy - 12, 960 - 75 + 150 * ease_out(q) * (0.6 + 0.4 * (k % 2)), yy + 12, 6, fill=K)
        pop_fit(d, t, 0.3, 960, 540, "¿Y SI LAS APPS DIJERAN LA VERDAD?", 120, C, 1750)
        slide_fit(d, t, 0.8, 960, 670, "algunas la dijeron: en entrevistas y en documentos internos", 52, C, 1550)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 620 * sc + sx, 860 - 80 * sc + sy, 960 + 620 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=R)
            text_c(d, 960 + sx, 857 + sy, "LO CONFESARON ELLOS", "A", 110, C, scale=sc, bg=R)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 COSAS QUE LAS APPS CONFESARON", 120, C, 1750)
        pop_fit(d, lt, 0.35, 960, 510, "(Y NO QUERÍAN QUE SEPAS)", 110, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                circle(d, cx, 720, 62 * p, fill=K2, outline=R, width=6)
                text_c(d, cx, 718, str(k + 1), "A", 70, Y, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 880, "con sus propias palabras · cada una con su fuente", 44, C, 1600)

# ---------- visuales ----------
def vis_attention(d, lt, cx, cy):
    """Persona -> puntitos de atención -> celu con corazones al azar; después pulso que salta 'cada tanto'. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        px, py = cx - 250, cy + 20
        person(d, px, py, 330, C)
        phx, phy = cx + 230, cy - 20
        phone(d, phx, phy, 230, 420, t=lt)
        hx0, hy0 = px, py - 95
        for k in range(10):
            f = (lt * 0.7 + k / 10) % 1.0
            x = lerp(hx0 + 60, phx - 80, f)
            y = lerp(hy0, phy - 40, f) - math.sin(f * math.pi) * 120
            circle(d, x, y, 12 * (1 - 0.4 * f), fill=Y)
        # corazones que aparecen a destiempo
        for k, tk in enumerate((0.7, 1.5, 3.4, 3.9)):
            q = prog(c, tk, 0.35)
            if 0 < q < 1:
                y = phy - 20 - 120 * ease_out(q)
                heart(d, phx + (k % 2 - 0.5) * 70, y, 90 * back(min(1, q * 2)), R)
        text_c(d, px, cy - 300, "TU ATENCIÓN", "A", 56, Y)
        text_c(d, cx, cy + 330, "«tu tiempo y tu atención consciente»", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        base = cy + 120
        x0, x1 = cx - 400, cx + 400
        d.line([S(x0), S(base), S(x1), S(base)], fill=GRIS, width=SI(6))
        spikes = [0.18, 0.31, 0.62, 0.71, 0.93]
        head = clamp(cc / 4.0)
        pts = []
        N = 160
        for i in range(int(N * head) + 1):
            u = i / N
            v = 0
            for s0 in spikes:
                v = max(v, math.exp(-((u - s0) / 0.015) ** 2))
            pts.append((S(x0 + (x1 - x0) * u), S(base - 6 - 300 * v)))
        if len(pts) > 1:
            d.line(pts, fill=Y, width=SI(8), joint="curve")
        for s0 in spikes:
            if head >= s0:
                q = back(prog(cc, s0 * 4.0, 0.3))
                heart(d, x0 + (x1 - x0) * s0, base - 360, 70 * q, R)
        text_c(d, cx, cy - 300, "UN LIKE «CADA TANTO»", "A", 60, C)
        text_c(d, cx, cy + 330, "el «golpecito de dopamina» que contó Parker", "SemiBold", 40, G)

def vis_anger(d, lt, cx, cy):
    """Balanza: 1 moneda para el like vs 5 para el enojo; después barras del valor del enojo 2017-2020. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        n = min(5, int(clamp((c - 0.5) / 2.5) * 5 + (1 if c > 0.5 else 0)))
        tilt = lerp(0, 0.22, ease_out(clamp((n - 1) / 4)))
        pvx, pvy = cx, cy - 60
        L = 330
        lx, ly = pvx - L * math.cos(tilt), pvy - L * math.sin(tilt)
        rx, ry = pvx + L * math.cos(tilt), pvy + L * math.sin(tilt)
        d.polygon([(S(pvx), S(pvy)), (S(pvx - 70), S(cy + 250)), (S(pvx + 70), S(cy + 250))], fill=GRIS)
        d.line([S(lx), S(ly), S(rx), S(ry)], fill=C, width=SI(14))
        circle(d, pvx, pvy, 18, fill=C)
        for (x, y) in ((lx, ly), (rx, ry)):
            d.line([S(x), S(y), S(x - 90), S(y + 110)], fill=G, width=SI(4))
            d.line([S(x), S(y), S(x + 90), S(y + 110)], fill=G, width=SI(4))
            rrect(d, x - 120, y + 106, x + 120, y + 124, 9, fill=C)
        coin(d, lx, ly + 85, 55)
        like(d, lx, ly - 70, 55)
        angry(d, rx, ry - 70 - 22 * n, 55)
        for k in range(n):
            coin(d, rx, ry + 85 - k * 22, 55)
        text_c(d, lx, ly + 190, "1 PUNTO", "A", 50, BLUE)
        text_c(d, rx, ry + 190, f"{n} PUNTOS", "A", 50, R)
        text_c(d, cx, cy + 340, "valor de cada reacción en 2017", "SemiBold", 40, G)
    else:
        cc = c - 5.5
        data = [("2017", 5.0, "5"), ("2018", 4.0, "4"), ("2020", 1.5, "1,5"), ("SEPT. 2020", 0.0, "0")]
        base = cy + 200
        for k, (lab, v, txt) in enumerate(data):
            x = cx - 300 + k * 200
            f = ease_out(prog(cc, 0.2 + k * 0.45, 0.6))
            if f <= 0: continue
            hh = max(8, 420 * v / 5.0 * f)
            rrect(d, x - 70, base - hh, x + 70, base, 12, fill=R if v > 0 else GREEN)
            text_c(d, x, base - hh - 45, txt, "A", 60, R if v > 0 else GREEN)
            text_c(d, x, base + 45, lab, "A", 36, C)
        d.line([S(cx - 400), S(base), S(cx + 400), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy - 330, "CUÁNTO VALÍA EL «ME ENOJA»", "A", 52, C)
        text_c(d, cx, cy + 340, "en el algoritmo, contra 1 punto del like", "SemiBold", 40, G)

def vis_docs(d, lt, cx, cy):
    """Documento interno con tachones que se corren y sello; después 3 chicas: 1 en rojo. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        dx, dy = cx - 20, cy - 30
        doc(d, dx, dy, 520, 600)
        text_c(d, dx, dy - 230, "PRESENTACIÓN INTERNA", "A", 40, K, bg=C)
        for k in range(6):
            yy = dy - 150 + k * 60
            w = 420 if k % 3 else 340
            if k == 3:
                q = ease_out(prog(c, 1.0, 0.6))
                text_c(d, dx, yy, "1 DE CADA 3", "A", 58, R, bg=C)
                if q < 0.95:
                    rrect(d, dx - 210 + 420 * q, yy - 24, dx + 210, yy + 24, 6, fill=K)
            else:
                rrect(d, dx - 210, yy - 14, dx - 210 + w, yy + 14, 6, fill=GRIS)
        p = prog(c, 2.0, 0.22)
        if p > 0:
            sc = lerp(2.0, 1.0, ease_out(p))
            sx, sy = shake(c, 2.2, 0.3, 10)
            rrect(d, dx + 120 - 150 * sc + sx, dy + 240 - 50 * sc + sy, dx + 120 + 150 * sc + sx, dy + 240 + 50 * sc + sy, 14, outline=R, width=8)
            text_c(d, dx + 120 + sx, dy + 238 + sy, "AÑO 2019", "A", 56, R, scale=sc, bg=C)
        text_c(d, cx, cy + 340, "lo publicó el Wall Street Journal en 2021", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        for k in range(3):
            x = cx - 270 + k * 270
            p = back(prog(cc, 0.1 + k * 0.2, 0.3))
            if p < 0.02: continue
            col = C
            if k == 2 and cc > 1.3:
                col = lerp_col(C, R, ease_out(prog(cc, 1.3, 0.5)))
            person(d, x, cy - 40, 300 * p, col)
            phone(d, x + 70, cy + 40, 60 * p + 1, 110 * p + 1)
        if cc > 1.3:
            pop_fit(d, cc, 1.3, cx, cy - 300, "«LO EMPEORA»", 80, R, 800)
        slide_fit(d, cc, 2.0, cx, cy + 230, "1 de cada 3 de las que ya se sentían", 40, C, 820)
        slide_fit(d, cc, 2.2, cx, cy + 285, "mal con su cuerpo (aclaración de Meta)", 40, C, 820)

def vis_sleep(d, lt, cx, cy):
    """Tele con cuenta regresiva al siguiente capítulo y reloj que avanza de noche; después barras +98%. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.5:
        tx, ty = cx - 120, cy - 110
        tv(d, tx, ty, 520, 330)
        n = 5 - int(clamp(c / 4.0) * 5)
        q = (c % 0.8) / 0.8
        circle(d, tx, ty - 10, 95, fill=K, outline=GRIS, width=12)
        d.arc([S(tx - 95), S(ty - 105), S(tx + 95), S(ty + 85)], -90, -90 + 360 * (1 - clamp(c / 4.0) * 5 % 1), fill=Y, width=SI(12))
        text_c(d, tx, ty - 10, str(max(n, 1)), "A", 110, Y)
        text_c(d, tx, ty + 120, "SIGUIENTE CAPÍTULO EN...", "A", 34, C, bg=K2)
        moon(d, cx + 300, cy - 290, 50, col=C)
        hours = ["23:00", "00:00", "01:00", "02:00", "03:00"]
        h = hours[min(4, int(c / 1.1))]
        digital(d, cx + 230, cy + 230, h)
        text_c(d, cx, cy + 340, "el que sigue arranca solo (autoplay)", "SemiBold", 40, G)
    else:
        cc = c - 5.5
        base = cy + 200
        for k, (lab, v, txt, col) in enumerate((("NO HACEN MARATONES", 1.0, "BASE", C), ("HACEN MARATONES", 1.98, "+98%", R))):
            x = cx - 190 + k * 380
            f = ease_out(prog(cc, 0.2 + k * 0.6, 0.8))
            if f <= 0: continue
            hh = 230 * v * f
            rrect(d, x - 110, base - hh, x + 110, base, 14, fill=col)
            text_c(d, x, base - hh - 50, txt, "A", 64, col)
            text_c(d, x, base + 50, lab, "A", 34, C)
        d.line([S(cx - 400), S(base), S(cx + 400), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy - 330, "CHANCES DE DORMIR MAL", "A", 56, C)
        text_c(d, cx, cy + 340, "423 jóvenes de 18 a 25 años, Bélgica", "SemiBold", 40, G)

def vis_limit(d, lt, cx, cy):
    """Celu con videos que pasan + contador hasta 260; después reloj de 60 min, aviso salteado y barras casi iguales. Ciclo 10 s."""
    c = lt % 10.0
    if c < 5.0:
        phx, phy = cx - 170, cy - 30
        w, h = 300, 560
        phone(d, phx, phy, w, h, t=lt)
        cols = [(80, 60, 140), (40, 110, 120), (150, 70, 60), (60, 90, 160), (120, 120, 40)]
        off = (c * 2.2) % 1.0
        top, bot = phy - h / 2 + 50, phy + h / 2 - 40
        for k in range(-1, 3):
            y0 = top + (k - off) * (bot - top)
            y1 = y0 + (bot - top) - 14
            a, b = max(top, y0), min(bot, y1)
            if b - a > 10:
                rrect(d, phx - w / 2 + 22, a, phx + w / 2 - 22, b, 14, fill=cols[(k + int(c * 2.2)) % 5])
        # flecha de deslizar
        fy = phy + 120 - 140 * ((c * 2.2) % 1.0)
        circle(d, phx + 70, fy, 26, fill=mix(C, K, 0.3))
        n = int(260 * ease_out(prog(c, 0.2, 4.2)))
        text_c(d, cx + 220, cy - 120, str(n), "A", 150, Y)
        text_c(d, cx + 220, cy + 10, "VIDEOS", "A", 60, C)
        if n >= 260:
            pop_fit(d, c, 4.4, cx + 220, cy + 120, "= HÁBITO", 60, R, 380)
        text_c(d, cx, cy + 340, "lo que calculó TikTok para engancharte", "SemiBold", 40, G)
    else:
        cc = c - 5.0
        if cc < 2.4:
            f = ease_out(prog(cc, 0.0, 1.2))
            clock(d, cx - 200, cy - 40, 180, f, turns=1, fill_deg=360)
            text_c(d, cx - 200, cy + 190, f"{int(60 * f)} MIN", "A", 70, Y)
            q = back(prog(cc, 1.2, 0.3))
            if q > 0.02:
                rrect(d, cx + 220 - 210 * q, cy - 160 * q, cx + 220 + 210 * q, cy + 160 * q, 28, fill=K2, outline=C, width=6)
                text_c(d, cx + 220, cy - 70, "¿SEGUIR", "A", 54, C, scale=q, bg=K2)
                text_c(d, cx + 220, cy - 10, "MIRANDO?", "A", 54, C, scale=q, bg=K2)
                pr = prog(cc, 1.8, 0.15)
                col = GREEN if pr > 0 else (80, 80, 80)
                bw = 120 * (1 - 0.1 * math.sin(pr * math.pi))
                rrect(d, cx + 220 - bw, cy + 50, cx + 220 + bw, cy + 120, 35, fill=col)
                text_c(d, cx + 220, cy + 84, "SÍ", "A", 48, K if pr > 0 else C, scale=q, bg=col)
        else:
            c2 = cc - 2.4
            base = cy + 200
            for k, (lab, v, txt, col) in enumerate((("ANTES", 108.5, "108,5", C), ("CON EL AVISO", 107.0, "107", R))):
                x = cx - 190 + k * 380
                f = ease_out(prog(c2, 0.1 + k * 0.5, 0.7))
                if f <= 0: continue
                hh = 420 * v / 108.5 * f
                rrect(d, x - 110, base - hh, x + 110, base, 14, fill=col)
                text_c(d, x, base - hh - 50, txt, "A", 64, col)
                text_c(d, x, base + 50, lab, "A", 36, C)
            d.line([S(cx - 400), S(base), S(cx + 400), S(base)], fill=G, width=SI(5))
            text_c(d, cx, cy - 340, "MINUTOS POR DÍA (ADOLESCENTES)", "A", 46, C)
        text_c(d, cx, cy + 340, "el aviso viene a los 60 minutos", "SemiBold", 40, G)

# ---------- capítulos ----------
CH = [
    (1, "TU TIEMPO ES EL NEGOCIO", vis_attention, "Sean Parker en Axios (09/11/2017) · Palihapitiya en Stanford (CNBC, 11/12/2017)", [
        ("¿QUIÉN DISEÑÓ ESTO?", "dos ex jefes de Facebook lo contaron en 2017"),
        ("«TU TIEMPO Y ATENCIÓN»", "consumir lo más posible: esa era la pregunta"),
        ("UN POCO DE DOPAMINA", "«cada tanto», con un like o un comentario"),
        ("UNA DEBILIDAD HUMANA", "«explotar una vulnerabilidad», dijo Parker"),
        ("«Y LO HICIMOS IGUAL»", "lo sabían y lo hicieron igual, admitió"),
        ("«SIENTO MUCHA CULPA»", "Palihapitiya, ex jefe de crecimiento de Facebook"),
        ("EL TRUCO PARA FRENAR", "apagá los avisos de likes y comentarios"),
    ]),
    (2, "5 PUNTOS POR ENOJARTE", vis_anger, "The Washington Post, 26/10/2021 (documentos de Frances Haugen)", [
        ("¿POR QUÉ HAY TANTA BRONCA?", "en tus redes parece que todos pelean"),
        ("LIKE = 1 PUNTO", "así medía Facebook cada reacción en 2017"),
        ("ENOJO = 5 PUNTOS", "cada emoji de reacción valía como 5 likes"),
        ("MÁS PUNTOS, MÁS GENTE", "el algoritmo le mostraba ese post a más personas"),
        ("2019: LO VIERON", "con más «me enoja» venían más mentiras y toxicidad"),
        ("LO BAJARON A CERO", "en 2020: menos mentiras, y la gente usaba igual"),
        ("EL TRUCO PARA FRENAR", "si algo te da bronca, no reacciones: seguí de largo"),
    ]),
    (3, "INSTAGRAM YA LO SABÍA", vis_docs, "WSJ, The Facebook Files (14/09/2021, vía Al Jazeera) · Meta (sept. 2021)", [
        ("¿TE HACE SENTIR PEOR?", "Instagram lo investigó por dentro"),
        ("ESTUDIOS INTERNOS", "los publicó el Wall Street Journal en 2021"),
        ("1 DE CADA 3 CHICAS", "de las que ya se sentían mal con su cuerpo..."),
        ("...DICE QUE EMPEORA", "eso decía una diapositiva interna de 2019"),
        ("«LA COMPARACIÓN ES PEOR»", "otra diapositiva: «es peor en Instagram»"),
        ("META RESPONDIÓ", "que a muchas no les cambia nada o las ayuda"),
        ("EL TRUCO PARA FRENAR", "dejá de seguir a quien te hace sentir mal"),
    ]),
    (4, "COMPITEN CON TU SUEÑO", vis_sleep, "Hastings en Fast Company (06/11/2017) · Exelmans y Van den Bulck, J. Clin. Sleep Med. (2017)", [
        ("¿UN CAPÍTULO MÁS?", "y cuando mirás la hora ya son las 3"),
        ("«COMPETIMOS CON EL SUEÑO»", "Reed Hastings, jefe de Netflix, en 2017"),
        ("«...Y VAMOS GANANDO»", "lo dijo así, en un evento en Los Ángeles"),
        ("423 JÓVENES DE 18 A 25", "un estudio en Bélgica sobre maratones de series"),
        ("8 DE CADA 10 LO HACEN", "ven varios capítulos seguidos de la misma serie"),
        ("98% MÁS CHANCES", "de dormir mal; la cabeza queda acelerada"),
        ("EL TRUCO PARA FRENAR", "apagá el autoplay y decidí cuántos ves antes"),
    ]),
    (5, "EL LÍMITE QUE NO LIMITA", vis_limit, "Documentos internos de TikTok, demanda de Kentucky (NPR, 11/10/2024)", [
        ("¿EL LÍMITE TE FRENA?", "documentos internos de TikTok, de una demanda"),
        ("260 VIDEOS", "lo que calcularon para formar el hábito"),
        ("MENOS DE 35 MINUTOS", "para engancharse, según los fiscales de Kentucky"),
        ("AVISO A LOS 60 MINUTOS", "y se puede saltear para seguir mirando"),
        ("DE 108,5 A 107 MINUTOS", "por día: lo que bajó el uso de los adolescentes"),
        ("«NO ES REDUCIR EL TIEMPO»", "escribió un gerente del proyecto"),
        ("EL TRUCO PARA FRENAR", "poné vos el límite desde los ajustes del celu"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_conf(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'confesión n de 5' en rojo."""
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
            slide_fit(d, lt, 0.8, 960, 820, f"confesión {n} de 5", 44, R, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LAS 5 CONFESIONES", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL TE INDIGNÓ MÁS?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios: ¿la 1, la 2... o la 5?", 52, C, 1400)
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
    SCENES_EP.append(chapter_conf(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.0, "pop"); ev(0.3, "pop", -0.3)
for k in range(4): ev(0.6 + k * 0.15, "rustle", (k - 1.5) * 0.3)
ev(0.8, "tap"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def vend(k): return CH_T0 + k * CH_DUR + CH_DUR
def cycles(k):
    v = CH_T0 + k * CH_DUR + 3.0
    return [v + c * 10 for c in range(3) if v + c * 10 + 7 < vend(k)]
# 1 atención: corazones a destiempo (pop) + picos (ding)
for tb in cycles(0):
    for tk in (0.7, 1.5, 3.4, 3.9): ev(tb + tk, "pop", 0.5)
    for s0 in (0.18, 0.31, 0.62, 0.71, 0.93): ev(tb + 5 + s0 * 4, "ding", (s0 - 0.5))
# 2 balanza: monedas (tick) + golpe; barras que bajan (thump)
for tb in cycles(1):
    ev(tb + 0.5, "tick", -0.4)
    for k in range(4): ev(tb + 1.0 + k * 0.5, "tick", 0.4)
    ev(tb + 3.1, "thump", 0.4)
    for k in range(4): ev(tb + 5.7 + k * 0.45, "tap", (k - 1.5) * 0.3)
    ev(tb + 7.4, "ding")
# 3 documento: papel (rustle), tachón (swipe), sello (stamp); chica en rojo (thump)
for tb in cycles(2):
    ev(tb + 0.1, "rustle"); ev(tb + 1.0, "swipe", 0.3); ev(tb + 2.0, "stamp", 0.3)
    for k in range(3): ev(tb + 5.1 + k * 0.2, "pop", (k - 1) * 0.4)
    ev(tb + 6.3, "thump", 0.4)
# 4 sueño: cuenta regresiva (tick), reloj (click), barras
for tb in cycles(3):
    for k in range(5): ev(tb + k * 0.8, "tick")
    for k in range(4): ev(tb + 1.1 + k * 1.1, "click", 0.4)
    ev(tb + 5.7, "pop", -0.4); ev(tb + 6.3, "thump", 0.4)
# 5 límite: deslizar videos (swipe), contador (tick), aviso (pop) y "sí" (tap), barras
for tb in cycles(4):
    for k in range(9): ev(tb + 0.2 + k * 0.45, "swipe", -0.4)
    ev(tb + 4.4, "stamp", 0.4)
    for k in range(4): ev(tb + 5.0 + k * 0.3, "tick", -0.3)
    ev(tb + 6.2, "pop", 0.4); ev(tb + 6.8, "toggle", 0.4)
    ev(tb + 7.5, "pop", -0.4); ev(tb + 8.0, "thump", 0.4)
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
