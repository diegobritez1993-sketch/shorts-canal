"""Video largo #6: 5 trampas que te hacen gastar de más (y cómo frenarlas). 3:00, 16:9.
Pilar: Curiosidades y hábitos (dinero). Profundiza Shorts #70 (señuelo) y #44 (cargos ocultos) y suma
anclaje, tarjeta vs. efectivo y el poder del "gratis". Enfoque nuevo: "trampas para gastar".
Datos verificados el 08/12/2026:
 1 Señuelo: Ariely, "Predictably Irrational" (2008), vía The Conversation (2019) y Wikipedia: 100 estudiantes;
   web US$ 59 / papel US$ 125 / papel + web US$ 125: 16% / 0% / 84%. Sin "solo papel": 68% web, 32% papel + web.
 2 Anclaje: Ariely, Loewenstein y Prelec, QJE 118(1), 2003, Exp. 1: 55 estudiantes de MBA del MIT; ¿lo comprarías
   por los 2 últimos dígitos de tu número de seguro social? Teclado inalámbrico: quintil alto US$ 55,64 vs. bajo
   US$ 16,09 (≈3,5 veces).
 3 Tarjeta: Prelec y Simester, Marketing Letters 12(1), 2001: subasta de entradas de básquet entre estudiantes de
   MBA del MIT; mitad pagaba con tarjeta, mitad en efectivo; la oferta promedio con tarjeta fue casi el doble
   (MSU Extension; el paper habla de "twice as high").
 4 Goteo: Blake, Moshary, Sweeney y Tadelis (Berkeley Haas newsroom 09/02/2021): web de entradas (StubHub) desde
   otoño 2015, la mitad de los usuarios de EE.UU. (millones) vio los cargos recién al final: ~14% más probable
   que compraran y gastaron ~21% más.
 5 Gratis: Shampanier, Mazar y Ariely, Marketing Science 2007, Exp. 2: 398 personas en el MIT; bombón fino 15¢ vs.
   chocolatito 1¢: 73% el fino; bajando 1¢ los dos (14¢ vs. gratis): 69% el gratis (entre los que eligieron uno).
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine_largo import *
import engine_largo as EL

DUR_TOTAL = 180.0
GRIS = (60, 60, 60)
CHOC = (96, 58, 36)
GOLD = (212, 170, 70)
SILVER = (190, 195, 205)
BILL = (70, 150, 90)
def SI(v): return int(round(S(v)))

# ---------- íconos propios ----------
def price_card(d, cx, cy, w, h, title, price, col, alpha=1.0, crossed=0.0):
    ink = mix(K, C, alpha)
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 24, fill=K2, outline=mix(K, col, alpha), width=7)
    text_c(d, cx, cy - h * 0.22, title, "A", 40, ink, bg=K2)
    text_c(d, cx, cy + h * 0.16, price, "A", 62, mix(K, col, alpha), bg=K2)
    if crossed > 0:
        d.line([S(cx - w / 2 + 10), S(cy + h / 2 - 10), S(lerp(cx - w / 2 + 10, cx + w / 2 - 10, crossed)),
                S(lerp(cy + h / 2 - 10, cy - h / 2 + 10, crossed))], fill=R, width=SI(14))

def anchor(d, cx, cy, s, col=C):
    circle(d, cx, cy - s * 0.48, s * 0.1, outline=col, width=int(max(4, s * 0.05)))
    rrect(d, cx - s * 0.04, cy - s * 0.4, cx + s * 0.04, cy + s * 0.42, s * 0.03, fill=col)
    rrect(d, cx - s * 0.25, cy - s * 0.28, cx + s * 0.25, cy - s * 0.2, s * 0.03, fill=col)
    d.arc([S(cx - s * 0.4), S(cy - s * 0.05), S(cx + s * 0.4), S(cy + s * 0.48)], 20, 160, fill=col, width=SI(s * 0.08))
    for sd in (-1, 1):
        x = cx + sd * s * 0.39
        d.polygon([(S(x - 0.1 * s), S(cy + s * 0.12)), (S(x + 0.1 * s), S(cy + s * 0.12)), (S(x), S(cy - s * 0.02))], fill=col)

def banknote(d, cx, cy, w, h, alpha=1.0):
    col = mix(K, BILL, alpha)
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 12, fill=col)
    rrect(d, cx - w / 2 + 14, cy - h / 2 + 14, cx + w / 2 - 14, cy + h / 2 - 14, 8, outline=mix(K, (180, 230, 190), alpha), width=4)
    circle(d, cx, cy, h * 0.26, outline=mix(K, (180, 230, 190), alpha), width=5)
    text_c(d, cx, cy, "$", "A", int(h * 0.34), mix(K, (200, 240, 210), alpha), bg=col)

def card(d, cx, cy, w, h):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 22, fill=(70, 90, 170))
    rrect(d, cx - w * 0.36, cy - h * 0.2, cx - w * 0.14, cy + h * 0.06, 8, fill=GOLD)
    d.rectangle([S(cx - w / 2), S(cy - h * 0.38), S(cx + w / 2), S(cy - h * 0.28)], fill=(40, 50, 100))
    for k in range(4):
        rrect(d, cx - w * 0.36 + k * w * 0.19, cy + h * 0.22, cx - w * 0.24 + k * w * 0.19, cy + h * 0.3, 4, fill=C)

def truffle(d, cx, cy, s):
    d.polygon([(S(cx - s * 0.62), S(cy + s * 0.1)), (S(cx + s * 0.62), S(cy + s * 0.1)), (S(cx + s * 0.4), S(cy + s * 0.55)), (S(cx - s * 0.4), S(cy + s * 0.55))], fill=GOLD)
    circle(d, cx, cy, s * 0.45, fill=CHOC)
    for k in range(3):
        d.arc([S(cx - s * 0.3), S(cy - s * 0.3 + k * s * 0.12), S(cx + s * 0.3), S(cy - s * 0.05 + k * s * 0.12)], 200, 340, fill=(140, 95, 60), width=SI(5))

def kiss(d, cx, cy, s):
    d.polygon([(S(cx), S(cy - s * 0.45)), (S(cx + s * 0.34), S(cy + s * 0.22)), (S(cx - s * 0.34), S(cy + s * 0.22))], fill=SILVER)
    d.chord([S(cx - s * 0.34), S(cy - s * 0.05), S(cx + s * 0.34), S(cy + s * 0.48)], 0, 180, fill=SILVER)
    d.line([S(cx), S(cy - s * 0.45), S(cx + s * 0.18), S(cy - s * 0.7)], fill=C, width=SI(5))

def bar(d, x, base, w, hh, col, val, lab, sz=60):
    if hh > 4:
        rrect(d, x - w / 2, base - hh, x + w / 2, base, 14, fill=col)
    if val:
        text_c(d, x, base - hh - 45, val, "A", sz, col)
    text_c(d, x, base + 45, lab, "A", 38, C)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        for k in range(5):                          # billetes que vuelan
            p = prog(t, 0.1 + k * 0.15, 2.5)
            if 0 < p < 1:
                x = 960 + (k - 2) * 260 + math.sin(t * 2 + k) * 40
                y = lerp(80, 300, ease_out(p)) + k % 2 * 30
                banknote(d, x, y, 180, 90, alpha=1 - p * 0.6)
        pop_fit(d, t, 0.2, 960, 500, "¿GASTÁS MÁS DE LO QUE QUERÉS?", 130, C, 1750)
        slide_fit(d, t, 0.7, 960, 630, "no es falta de voluntad: hay trampas armadas para eso", 50, C, 1500)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 520 * sc + sx, 860 - 80 * sc + sy, 960 + 520 * sc + sx, 860 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 857 + sy, "Y CAEMOS TODOS", "A", 110, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 360, "5 TRAMPAS QUE TE HACEN", 120, C, 1700)
        pop_fit(d, lt, 0.35, 960, 510, "GASTAR DE MÁS", 130, Y, 1700)
        for k in range(5):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 170
                rrect(d, cx - 55 * p, 720 - 95 * p, cx + 55 * p, 720 + 95 * p, 20 * p, fill=K2, outline=Y, width=6)
                text_c(d, cx, 718, str(k + 1), "A", 70, Y, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 900, "cada una con su estudio · y al final de cada una, cómo frenarla", 44, C, 1600)

# ---------- visuales (sincronizados con las ideas: idea k en lt 4k..4k+4) ----------
def vis_decoy(d, lt, cx, cy):
    """3 tarjetas de suscripción → barras 16/0/84 → se tacha 'solo papel' (la trampa) → barras 68/32."""
    xs = [cx - 290, cx, cx + 290]
    opts = [("SOLO WEB", "$59", Y), ("SOLO PAPEL", "$125", C), ("PAPEL + WEB", "$125", GREEN)]
    for k, (tt, pr, col) in enumerate(opts):
        p = back(prog(lt, 0.2 + k * 0.3, 0.3))
        if p < 0.02: continue
        alpha = lerp(1, 0.35, prog(lt, 16.6, 1.0)) if k == 1 else 1.0
        cross = prog(lt, 16.3, 0.5) if k == 1 else 0
        price_card(d, xs[k], cy - 220, 260 * p, 220 * p, tt, pr, col, alpha, cross)
    if 12 <= lt < 20:
        q = back(prog(lt, 12.6, 0.3))
        if q > 0.02:
            rrect(d, cx - 120 * q, cy - 380, cx + 120 * q, cy - 330, 25, fill=R)
            text_c(d, cx, cy - 356, "LA TRAMPA", "A", 34, C, scale=q, bg=R)
    base = cy + 220
    if 12 <= lt < 16:
        f = ease_out(prog(lt, 12.2, 1.0))
        bar(d, xs[0], base, 150, 260 * 0.16 * f, Y, f"{int(16 * f)}%", "WEB")
        bar(d, xs[1], base, 150, 0, G, "0%", "PAPEL")
        bar(d, xs[2], base, 150, 260 * 0.84 * f, GREEN, f"{int(84 * f)}%", "COMBO")
        d.line([S(cx - 420), S(base), S(cx + 420), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 340, "con las 3 opciones · 100 estudiantes", "SemiBold", 38, G)
    elif lt >= 20:
        f = ease_out(prog(lt, 20.2, 1.0))
        bar(d, xs[0], base, 150, 260 * 0.68 * f, Y, f"{int(68 * f)}%", "WEB")
        bar(d, xs[2], base, 150, 260 * 0.32 * f, GREEN, f"{int(32 * f)}%", "COMBO")
        d.line([S(cx - 420), S(base), S(cx + 420), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 340, "sin la opción trampa · 100 estudiantes", "SemiBold", 38, G)
    else:
        text_c(d, cx, cy + 120, "¿cuál elegís?" if lt < 12 else "¿y ahora?", "SemiBold", 50, C)
        text_c(d, cx, cy + 340, "precios de la suscripción, en dólares", "SemiBold", 38, G)

def vis_anchor(d, lt, cx, cy):
    """Ancla que baja + dígitos que giran como tragamonedas; después barras US$ 16 vs. US$ 56."""
    if lt < 16:
        drop = ease_out(prog(lt % 8, 0.1, 1.4))
        ay = lerp(cy - 520, cy - 60, drop)
        for k in range(10):                         # cadena
            yy = cy - 400 + k * 34
            if yy < ay - 70:
                circle(d, cx - 250, yy, 12, outline=G, width=5)
        anchor(d, cx - 250, ay, 230, Y)
        d.line([S(cx - 420), S(cy + 120), S(cx - 80), S(cy + 120)], fill=(70, 120, 200), width=SI(6))
        # tragamonedas de dígitos
        rrect(d, cx + 20, cy - 220, cx + 400, cy - 20, 30, fill=K2, outline=C, width=7)
        rnd = random.Random(int(lt // 4))
        fin = rnd.choice(["87", "12", "64", "35"])
        for j in range(2):
            stop = 1.2 + j * 0.5
            c4 = lt % 4
            dig = str(int(c4 * 31 + j * 7) % 10) if c4 < stop else fin[j]
            text_c(d, cx + 115 + j * 190, cy - 120, dig, "A", 140, Y if c4 >= stop else C, bg=K2)
        text_c(d, cx + 210, cy + 30, "2 últimos dígitos", "SemiBold", 36, G)
        text_c(d, cx + 210, cy + 150, "= ¿lo comprás por", "SemiBold", 40, C)
        text_c(d, cx + 210, cy + 200, "esa cantidad?", "SemiBold", 40, C)
    else:
        base = cy + 200
        data = [("DÍGITOS BAJOS", 16, C), ("DÍGITOS ALTOS", 56, Y)]
        for k, (lab, v, col) in enumerate(data):
            f = ease_out(prog(lt, 16.2 + k * 0.6, 1.0))
            bar(d, cx - 170 + k * 340, base, 200, 420 * v / 56 * f, col, f"US$ {int(round(v * f))}", lab, 70)
        d.line([S(cx - 360), S(base), S(cx + 360), S(base)], fill=G, width=SI(5))
        q = back(prog(lt, 20.2, 0.3))
        if q > 0.02:
            anchor(d, cx - 300, cy - 330, 120 * q, G)
        text_c(d, cx, cy - 400, "un teclado inalámbrico", "SemiBold", 40, C)
    text_c(d, cx, cy + 340, "lo que pagarían, en promedio · 55 personas", "SemiBold", 36, G)

def vis_card(d, lt, cx, cy):
    """Billete vs. tarjeta con martillo de subasta; las ofertas suben: la de tarjeta casi el doble."""
    p1 = back(prog(lt, 0.2, 0.35)); p2 = back(prog(lt, 0.6, 0.35))
    if lt >= 8 and p1 > 0.02:
        banknote(d, cx - 200, cy - 330, 280 * p1, 140 * p1)
    if lt >= 12 and p2 > 0.02:
        card(d, cx + 200, cy - 330, 250 * p2, 160 * p2)
    if lt < 8:                                       # martillo de subasta golpeando
        sw = abs(math.sin(lt * 3.0))
        hy = cy - 40 - 140 * sw
        d.line([S(cx - 160), S(hy), S(cx + 180), S(hy - 60 * sw)], fill=(150, 110, 70), width=SI(24))
        rrect(d, cx - 230, hy - 70, cx - 90, hy + 70, 18, fill=(120, 80, 50))
        rrect(d, cx - 240, hy - 50, cx - 80, hy - 34, 6, fill=GOLD)
        rrect(d, cx - 240, hy + 34, cx - 80, hy + 50, 6, fill=GOLD)
        rrect(d, cx - 300, cy + 40, cx - 20, cy + 90, 12, fill=(110, 80, 55))
        if sw < 0.15:
            for k in range(3):
                a = math.radians(200 + k * 30)
                d.line([S(cx - 160 + math.cos(a) * 140), S(cy + 40 + math.sin(a) * 60), S(cx - 160 + math.cos(a) * 200), S(cy + 40 + math.sin(a) * 90)], fill=Y, width=SI(8))
        text_c(d, cx, cy + 200, "¿CUÁNTO OFRECÉS?", "A", 70, Y)
    else:
        base = cy + 230
        f1 = ease_out(prog(lt, 9.0, 1.5))
        f2 = ease_out(prog(lt, 13.0, 1.5)) * (1.0 if lt < 16 else 1.0)
        h1 = 180 * f1
        h2 = 180 * f2 * (1 + 0.9 * ease_out(prog(lt, 16.2, 1.2)))
        bar(d, cx - 200, base, 200, h1, BILL, "", "EFECTIVO")
        if lt >= 12:
            bar(d, cx + 200, base, 200, h2, (90, 120, 220), "", "TARJETA")
        d.line([S(cx - 380), S(base), S(cx + 380), S(base)], fill=G, width=SI(5))
        if lt >= 16:
            q = back(prog(lt, 16.8, 0.3))
            if q > 0.02:
                rrect(d, cx + 200 - 170 * q, base - 400 - 40 * q, cx + 200 + 170 * q, base - 400 + 40 * q, 30 * q, fill=Y)
                text_c(d, cx + 200, base - 402, "CASI EL DOBLE", "A", 50, K, scale=q, bg=Y)
    text_c(d, cx, cy + 340, "oferta promedio por las mismas entradas", "SemiBold", 38, G)

def vis_drip(d, lt, cx, cy):
    """Ticket de compra: gotas que caen y suman cargos; el total crece. Después flechas +14% y +21%."""
    if lt < 16:
        c = lt % 8.0
        x0, x1 = cx - 260, cx + 260
        rrect(d, x0, cy - 330, x1, cy + 260, 26, fill=K2, outline=C, width=6)
        text_c(d, cx, cy - 280, "TU COMPRA", "A", 50, C, bg=K2)
        rrect(d, x0 + 40, cy - 210, x0 + 300, cy - 185, 10, fill=C)
        rrect(d, x1 - 130, cy - 210, x1 - 40, cy - 185, 10, fill=C)
        nfee = 0
        for k in range(3):
            tk = 1.2 + k * 1.6
            pf = prog(c, tk, 0.6)
            if 0 < pf < 1:                           # gota cayendo
                gy = lerp(cy - 520, cy - 140 + k * 60, ease_in_out(pf))
                circle(d, x1 + 60, gy, 22, fill=R)
                d.polygon([(S(x1 + 41), S(gy - 8)), (S(x1 + 79), S(gy - 8)), (S(x1 + 60), S(gy - 50))], fill=R)
            if pf >= 1:
                nfee += 1
                y = cy - 140 + k * 60
                text_l(d, x0 + 40, y, "+ cargo", "SemiBold", 36, R)
                rrect(d, x1 - 110, y - 12, x1 - 40, y + 12, 8, fill=R)
        d.line([S(x0 + 30), S(cy + 120), S(x1 - 30), S(cy + 120)], fill=G, width=SI(4))
        text_l(d, x0 + 40, cy + 185, "TOTAL", "A", 56, C)
        tw = 90 + 50 * nfee
        rrect(d, x1 - 40 - tw, cy + 168, x1 - 40, cy + 202, 10, fill=Y if nfee == 0 else R)
    else:
        for k, (lab, v, col) in enumerate([("COMPRARON", "+14%", Y), ("GASTARON", "+21%", R)]):
            x = cx - 190 + k * 380
            q = back(prog(lt, 16.2 + k * 4.0, 0.35))
            if q < 0.02: continue
            hgt = 200 + 80 * k
            d.polygon([(S(x - 90 * q), S(cy + 120)), (S(x + 90 * q), S(cy + 120)), (S(x + 90 * q), S(cy + 120 - hgt * q)),
                       (S(x + 150 * q), S(cy + 120 - hgt * q)), (S(x), S(cy + 120 - (hgt + 150) * q)),
                       (S(x - 150 * q), S(cy + 120 - hgt * q)), (S(x - 90 * q), S(cy + 120 - hgt * q))], fill=col)
            text_c(d, x, cy - 330 - 80 * k, v, "A", 90, col, scale=q)
            text_c(d, x, cy + 190, lab, "A", 48, C, scale=q)
        text_c(d, cx, cy + 270, "con los cargos al final vs. precio completo", "SemiBold", 34, C)
    text_c(d, cx, cy + 340, "esquema ilustrativo", "SemiBold", 36, G)

def vis_free(d, lt, cx, cy):
    """Bombón fino vs. chocolatito con etiquetas de precio; 15¢/1¢ → 14¢/GRATIS; donas 73% → 69%."""
    phase2 = lt >= 16
    xs = (cx - 200, cx + 200)
    p1 = back(prog(lt, 0.2, 0.35)); p2 = back(prog(lt, 0.5, 0.35))
    if p1 > 0.02: truffle(d, xs[0], cy - 300, 170 * p1)
    if p2 > 0.02: kiss(d, xs[1], cy - 290, 160 * p2)
    if lt >= 8:
        tags = [("14¢", Y), ("GRATIS", R)] if phase2 else [("15¢", Y), ("1¢", C)]
        for k, (tx, col) in enumerate(tags):
            t0 = 16.1 + k * 0.4 if phase2 else 8.1 + k * 0.3
            q = back(prog(lt, t0, 0.3))
            if q > 0.02:
                w = (190 if tx == "GRATIS" else 120) * q
                rrect(d, xs[k] - w, cy - 140 - 40 * q, xs[k] + w, cy - 140 + 40 * q, 20 * q, fill=col)
                text_c(d, xs[k], cy - 142, tx, "A", 58, K, scale=q, bg=col)
    if 12 <= lt < 16 or lt >= 20:
        vals = (0.73, 0.27) if lt < 16 else (0.31, 0.69)
        cols = (Y, G) if lt < 16 else (G, R)
        t0 = 12.2 if lt < 16 else 20.2
        for k in range(2):
            f = vals[k] * ease_out(prog(lt, t0 + k * 0.4, 1.2))
            donut(d, xs[k], cy + 120, 130, f, f"{int(round(f * 100))}%", cols[k])
    elif lt < 8:
        text_c(d, cx, cy + 120, "un bombón fino o un chocolatito", "SemiBold", 44, C)
    text_c(d, cx, cy + 340, "% de los que eligieron uno · 398 personas", "SemiBold", 36, G)

# ---------- capítulos ----------
CH = [
    (1, "LA OPCIÓN TRAMPA", vis_decoy, "Ariely, \"Predictably Irrational\" (2008) · vía The Conversation (2019)", [
        ("¿POR QUÉ ELEGISTE ESE?", "a veces una opción está ahí solo para empujarte"),
        ("100 ESTUDIANTES", "suscripción a una revista: elegí una"),
        ("3 OPCIONES", "web $59 · papel $125 · papel + web $125"),
        ("84% ELIGIÓ EL COMBO", "papel + web; el \"solo papel\" no lo eligió nadie"),
        ("SACARON \"SOLO PAPEL\"", "la opción que nadie había elegido"),
        ("EL COMBO CAYÓ AL 32%", "y la web barata subió al 68%"),
        ("EL TRUCO PARA FRENAR", "tapá la opción que nadie elige y decidí de nuevo"),
    ]),
    (2, "EL PRIMER NÚMERO MANDA", vis_anchor, "Ariely, Loewenstein y Prelec, Quarterly Journal of Economics (2003)", [
        ("¿CUÁNTO VALE ESTO?", "depende del primer número que veas"),
        ("55 ESTUDIANTES DEL MIT", "un teclado, vinos, chocolates, un libro..."),
        ("2 DÍGITOS AL AZAR", "los 2 últimos de su número de seguro social"),
        ("DESPUÉS: ¿CUÁNTO PAGÁS?", "cada uno anotó su precio máximo"),
        ("US$ 56 VS. US$ 16", "por el mismo teclado: dígitos altos vs. bajos"),
        ("MÁS DEL TRIPLE", "por un número que no tenía nada que ver"),
        ("EL TRUCO PARA FRENAR", "decidí cuánto pagarías antes de ver el precio"),
    ]),
    (3, "LA TARJETA NO DUELE", vis_card, "Prelec y Simester, Marketing Letters (2001) · vía MSU Extension", [
        ("¿TARJETA O EFECTIVO?", "parece lo mismo, pero tu cabeza no lo siente igual"),
        ("UNA SUBASTA EN EL MIT", "entradas para un partido de básquet"),
        ("MITAD: EN EFECTIVO", "si ganaban, pagaban con billetes"),
        ("MITAD: CON TARJETA", "mismas entradas, mismo partido"),
        ("OFRECIERON CASI EL DOBLE", "los que iban a pagar con tarjeta"),
        ("PAGAR NO DUELE IGUAL", "el billete lo ves irse; la tarjeta vuelve"),
        ("EL TRUCO PARA FRENAR", "¿lo pagarías en billetes? si no, pará"),
    ]),
    (4, "EL PRECIO QUE CRECE", vis_drip, "Blake, Moshary, Sweeney y Tadelis · Berkeley Haas (2021)", [
        ("¿POR QUÉ SUBE AL FINAL?", "ves un precio y al pagar es otro"),
        ("UNA WEB DE ENTRADAS", "lo probó con millones de usuarios, en 2015"),
        ("MITAD: PRECIO COMPLETO", "con los cargos incluidos desde el principio"),
        ("MITAD: CARGOS AL FINAL", "aparecían recién en el último paso"),
        ("14% MÁS COMPRARON", "terminaron la compra más seguido"),
        ("Y GASTARON 21% MÁS", "se llevaron entradas más caras"),
        ("EL TRUCO PARA FRENAR", "compará siempre el total del último paso"),
    ]),
    (5, "EL PODER DEL GRATIS", vis_free, "Shampanier, Mazar y Ariely, Marketing Science (2007)", [
        ("¿GRATIS ES MEJOR?", "tu cabeza se vuelve loca con el cero"),
        ("398 PERSONAS EN EL MIT", "un puesto ofrecía 2 chocolates"),
        ("FINO A 15¢, COMÚN A 1¢", "un bombón de lujo o un chocolatito"),
        ("73% ELIGIÓ EL FINO", "valía la pena pagar un poco más"),
        ("BAJARON 1¢ LOS DOS", "el fino a 14¢ y el común... gratis"),
        ("69% SE FUE AL GRATIS", "y la diferencia seguía siendo 14 centavos"),
        ("EL TRUCO PARA FRENAR", "preguntate: ¿lo querría si costara algo?"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_trap(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'trampa n de 5' y el número entra como etiqueta de precio."""
    _t0, _t1, base = chapter(n, title, beats, vis, src, t0, dur)
    def fn(d, t):
        lt = t - t0
        if lt < 3.0:
            p = prog(lt, 0.0, 0.3)
            if p > 0:
                sw = math.sin(lt * 5) * 0.08 * (1 - prog(lt, 0.3, 1.5))
                sc = back(p)
                x0, y0, x1, y1 = 960 - 250 * sc, 420 - 170 * sc, 960 + 250 * sc, 420 + 170 * sc
                rrect(d, x0 + sw * 300, y0, x1 + sw * 300, y1, 40 * sc, fill=Y)
                circle(d, x0 + 60 * sc + sw * 300, 420, 22 * sc, fill=K)
                text_c(d, 990 + sw * 300, 420, f"#{n}", "A", 250, K, scale=sc, bg=Y)
            pop_fit(d, lt, 0.45, 960, 720, title, 130, C, 1700)
            slide_fit(d, lt, 0.8, 960, 840, f"trampa {n} de 5", 44, G, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LAS 5 TRAMPAS", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿EN CUÁL CAÍSTE VOS?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contalo en los comentarios con el número", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a quien siempre dice \"era una oferta\"", 40, G, 1500)
    else:
        l3 = lt - 6.0
        e = back(prog(l3, 0, 0.35))
        if e > 0.02: warning(d, 960, 330, 260 * e)
        pop_fit(d, l3, 0.2, 960, 640, "NO DIGAS QUE NO TE AVISÉ", 140, Y, 1700)

SCENES_EP = [(0, CH_T0, intro)]
for k, (n, title, vis, src, beats) in enumerate(CH):
    SCENES_EP.append(chapter_trap(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
for k in range(5): ev(0.1 + k * 0.15, "rustle", (k - 2) * 0.4)
ev(0.2, "pop"); ev(0.7, "tap"); ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def V(k): return CH_T0 + k * CH_DUR + 3.0
# 1 señuelo: tarjetas (pop), barras (tick + thump), trampa (stamp), tachado (swipe)
v = V(0)
for k in range(3): ev(v + 0.2 + k * 0.3, "pop", (k - 1) * 0.5)
for k in range(3): ev(v + 12.3 + k * 0.3, "tick", 0.3 * (k - 1))
ev(v + 12.6, "stamp"); ev(v + 13.2, "thump"); ev(v + 16.3, "swipe")
for k in range(2): ev(v + 20.3 + k * 0.3, "tick", 0.3 * (k - 1))
ev(v + 21.2, "thump")
# 2 anclaje: ancla cae (thump) y tragamonedas (tick) cada 4 s; barras
v = V(1)
for c in (0, 8):
    ev(v + c + 1.4, "thump", -0.4)
for c in range(4):
    for k in range(6): ev(v + c * 4 + k * 0.2, "tick", 0.4)
    ev(v + c * 4 + 1.7, "ding", 0.4)
ev(v + 16.3, "tick", -0.3); ev(v + 16.9, "tick", 0.3); ev(v + 17.8, "thump"); ev(v + 20.2, "pop", -0.5)
# 3 tarjeta: martillazos, billete (rustle), tarjeta (click), sello
v = V(2)
for k in range(8):
    tk = (k + 0.5) * math.pi / 3.0
    if tk < 8: ev(v + tk, "click", -0.2)
ev(v + 8.2, "rustle", -0.4); ev(v + 12.6, "click", 0.4); ev(v + 16.8, "stamp")
# 4 goteo: gotas (tap) y cargos (buzz), flechas (shimmer)
v = V(3)
for c in (0, 8):
    for k in range(3):
        ev(v + c + 1.2 + k * 1.6 + 0.55, "tap", 0.5); ev(v + c + 1.3 + k * 1.6 + 0.6, "buzz", 0.3)
ev(v + 16.2, "shimmer", -0.4); ev(v + 20.2, "shimmer", 0.4); ev(v + 20.6, "thump")
# 5 gratis: chocolates (pop), etiquetas (pop), donas (tick + thump), GRATIS (stamp)
v = V(4)
ev(v + 0.2, "pop", -0.4); ev(v + 0.5, "pop", 0.4); ev(v + 8.1, "pop", -0.4); ev(v + 8.4, "pop", 0.4)
ev(v + 12.4, "tick", -0.4); ev(v + 12.8, "tick", 0.4); ev(v + 13.6, "thump")
ev(v + 16.1, "pop", -0.4); ev(v + 16.5, "stamp", 0.4)
ev(v + 20.4, "tick", -0.4); ev(v + 20.8, "tick", 0.4); ev(v + 21.6, "thump")
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
