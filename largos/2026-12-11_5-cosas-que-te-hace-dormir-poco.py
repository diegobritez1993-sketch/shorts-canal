"""Video largo #7: 5 cosas que te hace dormir poco (y no lo notás). 3:00, 16:9.
Pilar: Mente y emociones (sueño). Profundiza Shorts #6, #47 y #88 (sueño) con enfoque nuevo:
"lo que te cobra dormir poco" (rendimiento, hambre, defensas, vida social), sin repetir sus datos.
Datos verificados el 11/12/2026:
 1 Alcohol: Williamson y Feyer, Occup. Environ. Med. 57(10), 2000 (PubMed 10984335): 39 personas (30 del transporte
   + 9 militares), 28 h sin dormir; tras 17-19 h despiertos (22:30-01:00) rindieron igual o peor que con 0,05% de
   alcohol en sangre en algunas pruebas (velocidad y precisión de respuesta).
 2 Deuda: Van Dongen, Maislin, Mullington y Dinges, Sleep 26(2), 2003 (Science News; ScienceDaily 14/03/2003):
   48 voluntarios de 21 a 38 años; 8, 6 o 4 h por noche durante 14 días, u otro grupo 3 días sin dormir; los de 4 y 6 h
   cayeron como el grupo sin dormir al 2.º día; reportaban poco sueño ("only slightly sleepy").
 3 Hambre: Spiegel, Tasali, Penev y Van Cauter, Annals of Internal Medicine 2004 (UChicago Medicine dic. 2004):
   12 varones sanos de unos 20 años; 2 noches de 4 h en la cama vs. 2 de 10 h: leptina -18%, grelina +28%,
   hambre +24%; más ganas de dulces, salado y harinas.
 4 Resfrío: Prather et al., Sleep 2015 (UCSF News 31/08/2015): 164 voluntarios, sueño medido 1 semana con sensor
   de muñeca; virus de resfrío en gotas nasales, 1 semana en un hotel; < 6 h: 4,2 veces más probable resfriarse que
   > 7 h; < 5 h: 4,5 veces.
 5 Gente: Ben Simon y Walker, Nature Communications 2018 (UC Berkeley 14/08/2018): 18 jóvenes sanos, descansados y
   tras una noche sin dormir; video de una persona que se acerca, apretaban stop: sin dormir la frenaban 18-60% más
   lejos; +1.000 observadores online los vieron más solos y menos deseables para interactuar, y tras un clip de
   60 s se sintieron ellos mismos más aislados.
"""
import os, sys, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "motor"))
from engine_largo import *
import engine_largo as EL

DUR_TOTAL = 180.0
GRIS = (60, 60, 60)
BLUE = (90, 140, 230)
BEER = (235, 170, 40)
VIRUS = (120, 200, 90)
def SI(v): return int(round(S(v)))

# ---------- íconos propios ----------
def glass(d, cx, cy, w, h, level, col=BEER):
    """Vaso de vidrio que se llena (level 0..1) con espuma."""
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2, cy + h / 2
    if level > 0.01:
        ly = lerp(y1 - 12, y0 + 30, level)
        d.polygon([(S(lerp(x0, x0 + w * 0.08, (y1 - ly) / h) + 10), S(ly)), (S(lerp(x1, x1 - w * 0.08, (y1 - ly) / h) - 10), S(ly)),
                   (S(x1 - w * 0.08 - 10), S(y1 - 10)), (S(x0 + w * 0.08 + 10), S(y1 - 10))], fill=col)
        for k in range(4):
            circle(d, x0 + w * (0.22 + k * 0.19), ly, w * 0.11, fill=C)
    d.line([S(x0), S(y0), S(x0 + w * 0.08), S(y1), S(x1 - w * 0.08), S(y1), S(x1), S(y0)], fill=C, width=SI(8), joint="curve")

def wheel(d, cx, cy, r, col=C, rot=0.0):
    circle(d, cx, cy, r, outline=col, width=int(r * 0.16))
    circle(d, cx, cy, r * 0.2, fill=col)
    for a in (90, 210, 330):
        aa = math.radians(a) + rot
        d.line([S(cx), S(cy), S(cx + math.cos(aa) * r * 0.9), S(cy + math.sin(aa) * r * 0.9)], fill=col, width=SI(r * 0.13))

def bed(d, cx, cy, w, col=C):
    rrect(d, cx - w / 2, cy - w * 0.08, cx + w / 2, cy + w * 0.1, 12, fill=col)
    rrect(d, cx - w / 2, cy - w * 0.32, cx - w / 2 + w * 0.06, cy + w * 0.22, 8, fill=col)
    rrect(d, cx + w / 2 - w * 0.06, cy - w * 0.1, cx + w / 2, cy + w * 0.22, 8, fill=col)
    rrect(d, cx - w * 0.4, cy - w * 0.2, cx - w * 0.18, cy - w * 0.09, 14, fill=BLUE)

def virus(d, cx, cy, r, col=VIRUS, rot=0.0):
    for k in range(10):
        a = k / 10 * math.tau + rot
        x1, y1 = cx + math.cos(a) * r * 1.45, cy + math.sin(a) * r * 1.45
        d.line([S(cx), S(cy), S(x1), S(y1)], fill=col, width=SI(max(3, r * 0.12)))
        circle(d, x1, y1, r * 0.2, fill=col)
    circle(d, cx, cy, r, fill=col)
    circle(d, cx - r * 0.3, cy - r * 0.2, r * 0.18, fill=mix(col, K, 0.4))
    circle(d, cx + r * 0.35, cy + r * 0.25, r * 0.13, fill=mix(col, K, 0.4))

def drop(d, cx, cy, s, col=BLUE):
    circle(d, cx, cy, s * 0.5, fill=col)
    d.polygon([(S(cx - s * 0.45), S(cy - s * 0.2)), (S(cx + s * 0.45), S(cy - s * 0.2)), (S(cx), S(cy - s * 1.1))], fill=col)

def building(d, cx, cy, w, h, lit):
    rrect(d, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 10, fill=K2, outline=C, width=6)
    k = 0
    for r in range(4):
        for c in range(3):
            x = cx - w / 2 + w * (0.2 + c * 0.3); y = cy - h / 2 + h * (0.12 + r * 0.19)
            on = k < lit
            rrect(d, x - w * 0.09, y, x + w * 0.09, y + h * 0.11, 4, fill=Y if on else GRIS)
            k += 1
    rrect(d, cx - w * 0.12, cy + h / 2 - h * 0.14, cx + w * 0.12, cy + h / 2, 4, fill=C)

def cookie(d, cx, cy, s):
    circle(d, cx, cy, s * 0.5, fill=(200, 150, 90))
    for dx, dy in ((-0.2, -0.15), (0.15, -0.2), (0.05, 0.15), (-0.18, 0.2), (0.25, 0.1)):
        circle(d, cx + dx * s, cy + dy * s, s * 0.07, fill=(90, 55, 30))

def candy(d, cx, cy, s, col=R):
    circle(d, cx, cy, s * 0.3, fill=col)
    for sd in (-1, 1):
        d.polygon([(S(cx + sd * s * 0.25), S(cy)), (S(cx + sd * s * 0.6), S(cy - s * 0.22)), (S(cx + sd * s * 0.6), S(cy + s * 0.22))], fill=col)

def bread(d, cx, cy, s):
    d.chord([S(cx - s * 0.5), S(cy - s * 0.45), S(cx + s * 0.5), S(cy + s * 0.15)], 180, 360, fill=(220, 170, 100))
    rrect(d, cx - s * 0.45, cy - s * 0.16, cx + s * 0.45, cy + s * 0.3, 10, fill=(220, 170, 100))
    for k in range(3):
        d.line([S(cx - s * 0.25 + k * s * 0.22), S(cy - s * 0.3), S(cx - s * 0.15 + k * s * 0.22), S(cy - s * 0.1)], fill=(160, 110, 60), width=SI(5))

def gauge_v(d, x, top, bot, frac, col, lab, val):
    rrect(d, x - 50, top, x + 50, bot, 50, fill=K2, outline=C, width=5)
    if frac > 0.02:
        rrect(d, x - 36, bot - 14 - (bot - top - 28) * frac, x + 36, bot - 14, 36, fill=col)
    text_c(d, x, bot + 45, lab, "A", 40, C)
    if val: text_c(d, x, top - 50, val, "A", 66, col)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        p = ease_out(prog(t, 0.0, 1.2))
        moon(d, 960 - 640, 230 - 60 * (1 - p), 80, Y, K)
        zzz(d, 960 - 600, 230, t, C)
        pop_fit(d, t, 0.15, 960, 470, "¿DORMÍS MENOS DE 7 HORAS?", 130, C, 1750)
        slide_fit(d, t, 0.7, 960, 600, "tu cuerpo te pasa la factura, aunque no lo sientas", 50, C, 1500)
        lv = 1 - 0.85 * prog(t, 1.2, 2.6)                # batería que se vacía
        battery(d, 960 + 600, 230, 220, 110, lv, GREEN if lv > 0.5 else (Y if lv > 0.25 else R))
        if t >= 4:
            q = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(q)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 520 * sc + sx, 820 - 80 * sc + sy, 960 + 520 * sc + sx, 820 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 817 + sy, "Y NI TE ENTERÁS", "A", 110, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 340, "5 COSAS QUE TE HACE", 120, C, 1700)
        pop_fit(d, lt, 0.35, 960, 490, "DORMIR POCO", 140, Y, 1700)
        for k in range(5):
            q = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if q > 0.02:
                cx = 960 + (k - 2) * 170
                circle(d, cx, 700, 70 * q, fill=K2, outline=Y, width=6)
                text_c(d, cx, 698, str(k + 1), "A", 70, Y, scale=q, bg=K2)
        slide_fit(d, lt, 2.4, 960, 880, "cada una con su estudio · y al final de cada una, qué hacer", 44, C, 1600)

# ---------- visuales (idea k en lt 4k..4k+4) ----------
def vis_alcohol(d, lt, cx, cy):
    """Reloj que cuenta horas despierto ↔ vaso que se llena; = ; día de 6 a 1; volante prohibido."""
    if lt < 8:
        hrs = 28 * ease_in_out(prog(lt, 4.0, 3.6)) if lt >= 4 else 0
        person(d, cx - 230, cy - 110, 200, C)
        clock(d, cx + 160, cy - 140, 170, hrs / 12.0, turns=1, fill_deg=360 if hrs < 12 else 360)
        text_c(d, cx + 160, cy + 110, f"{int(hrs)} H DESPIERTO", "A", 64, Y if hrs < 17 else R)
        if lt < 4:
            for k in range(3):
                person(d, cx - 330 + k * 90, cy + 230, 90, G)
            text_c(d, cx + 160, cy + 230, "39 personas", "SemiBold", 44, C)
    elif lt < 12:
        lv = ease_out(prog(lt, 8.3, 2.5)) * 0.6
        glass(d, cx, cy - 60, 260, 340, lv)
        text_c(d, cx, cy + 190, "otro día: con alcohol", "SemiBold", 46, C)
    elif lt < 16:
        q1 = back(prog(lt, 12.1, 0.3)); q2 = back(prog(lt, 12.6, 0.3)); q3 = back(prog(lt, 13.0, 0.3))
        if q1 > 0.02:
            clock(d, cx - 230, cy - 120, 130 * q1, 0.5, turns=1, fill_deg=18 * 30 / 1.0 if False else 360)
            text_c(d, cx - 230, cy + 70, "17-19 H", "A", 76, Y, scale=q1)
        if q3 > 0.02:
            text_c(d, cx, cy - 120, "=", "A", 140, C, scale=q3)
        if q2 > 0.02:
            glass(d, cx + 230, cy - 120, 150 * q2, 200 * q2, 0.35)
            text_c(d, cx + 230, cy + 70, "0,05%", "A", 76, R, scale=q2)
        text_c(d, cx, cy + 200, "de alcohol en sangre", "SemiBold", 44, C)
    elif lt < 20:
        x0, x1, yb = cx - 380, cx + 380, cy - 20
        f = ease_in_out(prog(lt, 16.3, 2.6))
        d.line([S(x0), S(yb), S(x1), S(yb)], fill=GRIS, width=SI(14))
        d.line([S(x0), S(yb), S(lerp(x0, x1, f)), S(yb)], fill=mix(Y, R, f), width=SI(14))
        sun(d, x0, yb - 150, 46, lt, Y)
        q = prog(lt, 18.6, 0.4)
        if q > 0: moon(d, x1, yb - 150, 60 * back(q), C, K)
        text_c(d, x0, yb + 70, "6:00", "A", 60, C); text_c(d, x1, yb + 70, "1:00", "A", 60, C)
        hh = int(19 * f)
        text_c(d, cx, yb - 150, f"{hh} H", "A", 90, Y if hh < 17 else R)
        text_c(d, cx, cy + 200, "un día largo cualquiera", "SemiBold", 44, C)
    else:
        q = back(prog(lt, 20.2, 0.35))
        if q > 0.02:
            wheel(d, cx, cy - 80, 170 * q, C, rot=math.sin(lt * 2) * 0.25)
        ban(d, cx, cy - 80, 240, prog(lt, 20.8, 0.5), width=30)
        text_c(d, cx, cy + 230, "muchas horas despierto = no manejes", "SemiBold", 42, C)
    text_c(d, cx, cy + 340, "pruebas de velocidad y precisión · 39 personas", "SemiBold", 34, G)

def vis_debt(d, lt, cx, cy):
    """Gráfico: 14 días con 8, 6 y 4 h; la línea de 6 h baja hasta 'día 2 sin dormir'; termómetro de lo que sentían."""
    x0, x1, yt, yb = cx - 360, cx + 360, cy - 320, cy + 180
    if lt < 8:
        for k, hh in enumerate((8, 6, 4)):
            q = back(prog(lt, 0.3 + k * 0.35, 0.3))
            if q > 0.02:
                bx = cx - 260 + k * 260
                bed(d, bx, cy - 60, 200 * q, C)
                text_c(d, bx, cy + 80, f"{hh} H", "A", 70, [GREEN, Y, R][k], scale=q)
        text_c(d, cx, cy + 220, "48 voluntarios · de 21 a 38 años", "SemiBold", 42, C)
    else:
        # ejes
        d.line([S(x0), S(yt), S(x0), S(yb), S(x1), S(yb)], fill=G, width=SI(5))
        text_c(d, x0 - 10, yb + 40, "día 1", "SemiBold", 32, G)
        text_c(d, x1 - 20, yb + 40, "día 14", "SemiBold", 32, G)
        text_c(d, cx, yt - 50, "RENDIMIENTO", "A", 44, C)
        f = ease_out(prog(lt, 8.3, 3.2))
        drops = [(GREEN, 0.03, "8 H"), (Y, 0.55, "6 H"), (R, 0.8, "4 H")]
        for col, dv, lab in drops:
            pts = []
            for i in range(31):
                u = i / 30 * f
                yy = yt + 40 + (yb - yt - 80) * dv * (u ** 0.85) + math.sin(u * 30 + dv * 9) * 6
                pts.append((S(lerp(x0, x1, u)), S(yy)))
            d.line(pts, fill=col, width=SI(9 if lab == "6 H" else 7), joint="curve")
            if f > 0.97:
                text_l(d, x1 + 12, pts[-1][1] / SS, lab, "A", 36, col)
        if lt >= 12:
            # línea punteada: grupo sin dormir al 2.º día
            yy = yt + 40 + (yb - yt - 80) * 0.55
            q = prog(lt, 12.2, 0.8)
            for k in range(int(22 * q)):
                xx = x0 + k * 33
                d.line([S(xx), S(yy), S(xx + 18), S(yy)], fill=C, width=SI(5))
            if lt < 16:
                text_c(d, cx - 90, yy - 40, "sin dormir, día 2", "SemiBold", 34, C)
        if 16 <= lt < 20:
            q = back(prog(lt, 16.2, 0.35))
            if q > 0.02:
                yy = yt + 40 + (yb - yt - 80) * 0.55
                circle(d, x1, yy, 34 * q, outline=Y, width=8)
                rrect(d, cx - 230 * q, yt + 10, cx + 230 * q, yt + 90, 30, fill=Y)
                text_c(d, cx, yt + 48, "6 H = 2 DÍAS SIN DORMIR", "A", 44, K, scale=q, bg=Y)
        if lt >= 20:
            # globito: "estoy bien"
            q = back(prog(lt, 20.2, 0.35))
            if q > 0.02:
                rrect(d, cx - 220 * q, cy + 230 - 50 * q, cx + 220 * q, cy + 230 + 50 * q, 40 * q, fill=C)
                d.polygon([(S(cx - 60), S(cy + 270)), (S(cx - 20), S(cy + 270)), (S(cx - 70), S(cy + 300))], fill=C)
                text_c(d, cx, cy + 228, "\"YO ESTOY BIEN\"", "A", 52, K, scale=q, bg=C)
                if lt >= 24:
                    d.line([S(cx - 230), S(cy + 270), S(lerp(cx - 230, cx + 230, prog(lt, 24.3, 0.4))), S(cy + 190)], fill=R, width=SI(12))
    if lt < 20 or lt >= 24:
        text_c(d, cx, cy + 340, "horas por noche, durante 2 semanas", "SemiBold", 36, G)

def vis_hunger(d, lt, cx, cy):
    """Luna + reloj de 4 h; termómetros de leptina (baja) y grelina (sube); plato con +24%; antojos."""
    if lt < 8:
        moon(d, cx - 200, cy - 140, 110, Y, K)
        zzz(d, cx - 150, cy - 220, lt, C)
        f = ease_out(prog(lt, 4.2, 1.5))
        clock(d, cx + 180, cy - 120, 150, f, turns=0.34, fill_deg=360)
        text_c(d, cx + 180, cy + 80, "4 H" if lt >= 4 else "12 JÓVENES", "A", 64, Y)
        for k in range(2 if lt >= 4 else 0):
            moon(d, cx - 60 + k * 120, cy + 220, 40, C, K)
        text_c(d, cx, cy + 150 if lt < 4 else cy + 290, "sanos, de unos 20 años" if lt < 4 else "2 noches así", "SemiBold", 42, C)
    elif lt < 16:
        top, bot = cy - 280, cy + 160
        fL = 0.7 * (1 - 0.18 * ease_out(prog(lt, 8.4, 1.3)))
        fG = 0.55 * (1 + 0.28 * ease_out(prog(lt, 12.4, 1.3)))
        gauge_v(d, cx - 170, top, bot, fL, BLUE, "LLENO", "-18%" if lt >= 9 else "")
        a = 1.0 if lt >= 12 else 0.35
        gauge_v(d, cx + 170, top, bot, fG, mix(K, R, a), "HAMBRE", "+28%" if lt >= 13 else "")
        if lt >= 8.4 and lt < 12:
            d.polygon([(S(cx - 170 - 26), S(cy + 260)), (S(cx - 170 + 26), S(cy + 260)), (S(cx - 170), S(cy + 300))], fill=BLUE)
        if lt >= 12.4:
            d.polygon([(S(cx + 170 - 26), S(cy + 300)), (S(cx + 170 + 26), S(cy + 300)), (S(cx + 170), S(cy + 260))], fill=R)
        text_c(d, cx, cy + 340, "hormonas, vs. 2 noches de 10 h en la cama", "SemiBold", 34, G)
        return
    elif lt < 20:
        circle(d, cx, cy - 80, 210, fill=K2, outline=C, width=8)
        circle(d, cx, cy - 80, 140, outline=GRIS, width=5)
        d.line([S(cx - 290), S(cy - 200), S(cx - 290), S(cy + 40)], fill=C, width=SI(10))
        for k in (-1, 0, 1):
            d.line([S(cx - 290 + k * 16), S(cy - 200), S(cx - 290 + k * 16), S(cy - 140)], fill=C, width=SI(6))
        rrect(d, cx + 275, cy - 200, cx + 305, cy + 40, 12, fill=C)
        f = ease_out(prog(lt, 16.3, 1.4))
        text_c(d, cx, cy - 80, f"+{int(round(24 * f))}%", "A", 110, R, bg=K2)
        text_c(d, cx, cy + 210, "más hambre", "A", 60, C)
    else:
        items = [(cookie, -250, "DULCE"), (candy, 0, "SALADO"), (bread, 250, "HARINAS")]
        for k, (fn, dx, lab) in enumerate(items):
            q = back(prog(lt, 20.2 + k * 0.35, 0.3))
            if q > 0.02:
                yy = cy - 100 + math.sin(lt * 3 + k) * 10
                if fn is candy:
                    x = cx + dx
                    rrect(d, x - 55 * q, yy - 40 * q, x + 55 * q, yy + 90 * q, 18 * q, fill=C)
                    d.chord([S(x - 55 * q), S(yy - 100 * q), S(x + 55 * q), S(yy + 10 * q)], 180, 360, fill=G)
                    for k2 in (-1, 0, 1):
                        circle(d, x + k2 * 22 * q, yy - 65 * q, 6 * q, fill=K)
                    text_c(d, x, yy + 25 * q, "SAL", "A", int(40 * q) + 1, K, bg=C)
                else:
                    fn(d, cx + dx, yy, 170 * q)
                text_c(d, cx + dx, cy + 60, lab, "A", 44, C, scale=q)
        text_c(d, cx, cy + 200, "lo que más se antojaba", "SemiBold", 44, C)
    text_c(d, cx, cy + 340, "12 varones sanos · 2 noches de 4 h", "SemiBold", 36, G)

def vis_cold(d, lt, cx, cy):
    """Reloj-sensor en la muñeca; gotas con virus; hotel con días; barras x1 / x4,2 / x4,5; escudo."""
    if lt < 4:
        rrect(d, cx - 300, cy - 60, cx + 300, cy + 60, 50, fill=(200, 160, 130))
        rrect(d, cx - 90, cy - 140, cx + 90, cy + 140, 30, fill=K2, outline=C, width=7)
        for k in range(6):
            hgt = 20 + 40 * abs(math.sin(lt * 2 + k * 0.9))
            rrect(d, cx - 60 + k * 23, cy + 50 - hgt, cx - 46 + k * 23, cy + 50, 4, fill=Y)
        zzz(d, cx + 140, cy - 140, lt, C)
        text_c(d, cx, cy + 230, "164 voluntarios · 1 semana", "SemiBold", 44, C)
    elif lt < 8:
        c = (lt - 4) % 2.0
        circle(d, cx, cy + 40, 170, fill=(200, 160, 130))
        d.polygon([(S(cx - 40), S(cy + 60)), (S(cx + 40), S(cy + 60)), (S(cx), S(cy - 60))], fill=(170, 130, 105))
        rrect(d, cx - 30, cy - 330, cx + 30, cy - 200, 14, fill=C)
        circle(d, cx, cy - 345, 40, fill=R)
        yy = lerp(cy - 190, cy - 70, ease_in_out(prog(c, 0.2, 0.9)))
        if c < 1.15: drop(d, cx, yy, 36)
        virus(d, cx - 230, cy - 190, 34, rot=lt)
        virus(d, cx + 230, cy - 230, 26, rot=-lt)
        text_c(d, cx, cy + 260, "virus de resfrío, a propósito", "SemiBold", 44, C)
    elif lt < 12:
        lit = int(12 * prog(lt, 8.2, 3.2))
        building(d, cx - 160, cy - 40, 300, 420, lit)
        for k in range(7):
            q = prog(lt, 8.3 + k * 0.45, 0.2)
            x = cx + 130 + (k % 2) * 110; y = cy - 230 + (k // 2) * 100
            rrect(d, x - 40, y - 40, x + 40, y + 40, 10, fill=K2, outline=G, width=4)
            if q > 0:
                d.line([S(x - 22), S(y), S(x - 5), S(y + 20), S(x + 25), S(y - 22)], fill=GREEN, width=SI(8))
        text_c(d, cx, cy + 260, "control diario: ¿se enfermó?", "SemiBold", 44, C)
    elif lt < 20:
        base = cy + 130
        data = [("+7 H", 1.0, GREEN, "x1"), ("-6 H", 4.2, Y, "x4,2"), ("-5 H", 4.5, R, "x4,5")]
        for k, (lab, v, col, val) in enumerate(data):
            t0 = 12.2 + k * 0.8 if k < 2 else 16.2
            f = ease_out(prog(lt, t0, 1.1))
            if f <= 0: continue
            x = cx - 250 + k * 250
            hh = 400 * v / 4.5 * f
            rrect(d, x - 80, base - hh, x + 80, base, 14, fill=col)
            text_c(d, x, base - hh - 45, val, "A", 62, col)
            text_c(d, x, base + 45, lab, "A", 44, C)
            if f > 0.9 and k > 0:
                virus(d, x, base - hh / 2, 22, C, rot=lt)
        d.line([S(cx - 380), S(base), S(cx + 380), S(base)], fill=G, width=SI(5))
        text_c(d, cx, cy + 260, "chance de resfriarse según el sueño medido", "SemiBold", 38, C)
    else:
        q = back(prog(lt, 20.2, 0.35))
        if q > 0.02:
            s = 260 * q
            d.polygon([(S(cx - s * 0.6), S(cy - 120 - s * 0.6)), (S(cx + s * 0.6), S(cy - 120 - s * 0.6)), (S(cx + s * 0.6), S(cy - 120)),
                       (S(cx), S(cy - 120 + s * 0.75)), (S(cx - s * 0.6), S(cy - 120))], fill=GREEN)
            moon(d, cx, cy - 170, 70 * q, K, GREEN)
        for k in range(4):
            a = lt * 1.2 + k * math.pi / 2
            rr = 260 + 30 * math.sin(lt * 3 + k)
            virus(d, cx + math.cos(a) * rr, cy - 120 + math.sin(a) * rr * 0.75, 22, mix(K, VIRUS, 0.6), rot=lt)
        text_c(d, cx, cy + 230, "dormir: tu defensa más barata", "SemiBold", 44, C)
    text_c(d, cx, cy + 340, "veces más probable que durmiendo +7 h · 164 personas", "SemiBold", 29, G)

def vis_space(d, lt, cx, cy):
    """Una persona se acerca; botón stop; descansado vs. sin dormir (más lejos); +1.000 que miran; contagio."""
    if lt < 4:
        person(d, cx - 250, cy - 80, 230, R)
        zzz(d, cx - 200, cy - 230, lt, G)
        for k in range(3):
            q = back(prog(lt, 0.3 + k * 0.2, 0.3))
            if q > 0.02:
                person(d, cx + 160 + k * 100, cy - 60, 130 * q, G)
        text_c(d, cx, cy + 200, "dormir poco te aleja", "SemiBold", 44, C)
    elif lt < 8:
        for k, (lab, col) in enumerate((("DESCANSADOS", Y), ("SIN DORMIR", R))):
            q = back(prog(lt, 4.3 + k * 0.5, 0.3))
            if q > 0.02:
                x = cx - 190 + k * 380
                person(d, x, cy - 100, 230 * q, col)
                if k == 0: moon(d, x + 90, cy - 250, 34 * q, C, K)
                text_c(d, x, cy + 120, lab, "A", 48, C, scale=q)
        text_c(d, cx, cy + 230, "18 jóvenes · las 2 veces cada uno", "SemiBold", 42, C)
    elif lt < 16:
        # yo a la izquierda, el otro se acerca desde la derecha
        tired = lt >= 12
        stopx = cx + (40 if not tired else 220)
        c = (lt - 8) % 4.0
        px = max(stopx, lerp(cx + 400, cx - 200, ease_in_out(prog(c, 0.2, 2.6))))
        person(d, cx - 300, cy - 60, 220, R if tired else Y)
        if tired:
            for k in range(3): text_c(d, cx - 240 + k * 30, cy - 230 - k * 30, "z", "Black", 40 + k * 8, G)
        person(d, px + 100, cy - 60, 220, C)
        if px <= stopx + 1:
            q = back(prog(c, 0.2 + 2.6 * (lerp(cx + 400, cx - 200, 0) - stopx) / 600 + 0.05, 0.3))
            rrect(d, px - 60, cy - 300, px + 60, cy - 240, 14, fill=R)
            text_c(d, px, cy - 271, "STOP", "A", 40, C, bg=R)
        # distancia
        d.line([S(cx - 220), S(cy + 150), S(px + 20), S(cy + 150)], fill=Y if not tired else R, width=SI(8))
        for xx in (cx - 220, px + 20):
            d.line([S(xx), S(cy + 125), S(xx), S(cy + 175)], fill=C, width=SI(6))
        if lt >= 14.5:
            q = back(prog(lt, 14.5, 0.35))
            if q > 0.02:
                rrect(d, cx - 230 * q, cy + 200, cx + 230 * q, cy + 280, 30, fill=R)
                text_c(d, cx, cy + 238, "18% A 60% MÁS LEJOS", "A", 46, C, scale=q, bg=R)
        else:
            text_c(d, cx, cy + 240, "sin dormir" if tired else "descansados", "SemiBold", 46, C)
    elif lt < 24:
        rrect(d, cx - 200, cy - 330, cx + 200, cy - 90, 20, fill=K2, outline=C, width=6)
        person(d, cx, cy - 200, 150, R)
        rnd = random.Random(5)
        n = int(48 * prog(lt, 16.1, 2.0))
        grey = prog(lt, 20.3, 1.5)
        for k in range(n):
            x = cx - 380 + (k % 12) * 69; y = cy - 10 + (k // 12) * 62
            col = mix(C, (110, 110, 140), grey * (0.6 + 0.4 * rnd.random()))
            person(d, x, y, 60, col)
        text_c(d, cx, cy + 270, "+1.000 personas mirando" if lt < 20 else "y ellos también se sintieron aislados", "SemiBold", 40, C)
    else:
        moon(d, cx - 200, cy - 140, 100, Y, K)
        q = back(prog(lt, 24.3, 0.35))
        if q > 0.02:
            bubble(d, cx + 170, cy - 150, 220 * q, C)
            heart(d, cx, cy + 120, 140 * q, R)
        text_c(d, cx, cy + 260, "primero dormí, después juzgá", "SemiBold", 44, C)
    text_c(d, cx, cy + 340, "18 jóvenes · +1.000 observadores online", "SemiBold", 36, G)

def hook_alcohol(d, lt, cx, cy):
    wheel(d, cx, cy - 80, 180, C, rot=math.sin(lt * 1.5) * 0.4)
    zzz(d, cx + 160, cy - 240, lt, Y)
    text_c(d, cx, cy + 210, "¿cansado al volante?", "SemiBold", 46, C)

def hook_hunger(d, lt, cx, cy):
    moon(d, cx - 180, cy - 120, 100, Y, K)
    q = back(prog(lt, 0.4, 0.35))
    if q > 0.02: cookie(d, cx + 170, cy - 100, 180 * q)
    text_c(d, cx, cy + 210, "a la noche, la heladera llama", "SemiBold", 46, C)

def hook_cold(d, lt, cx, cy):
    person(d, cx, cy - 60, 280, C)
    for k in range(5):
        a = lt * 1.0 + k * math.tau / 5
        virus(d, cx + math.cos(a) * 260, cy - 80 + math.sin(a) * 200, 26, VIRUS, rot=lt)
    text_c(d, cx, cy + 230, "otro resfrío más", "SemiBold", 46, C)

def shifted(vis, hook):
    def f(d, lt, cx, cy):
        if lt < 4:
            hook(d, lt, cx, cy)
            src = {vis_alcohol: "pruebas de velocidad y precisión · 39 personas", vis_hunger: "12 varones sanos · 2 noches de 4 h",
                   vis_cold: "veces más probable que durmiendo +7 h · 164 personas"}[vis]
            text_c(d, cx, cy + 340, src, "SemiBold", 34, G)
        else:
            vis(d, lt - 4, cx, cy)
    return f

# ---------- capítulos ----------
CH = [
    (1, "COMO SI HUBIERAS TOMADO", shifted(vis_alcohol, hook_alcohol), "Williamson y Feyer, Occupational and Environmental Medicine (2000)", [
        ("¿DORMISTE POCO Y MANEJÁS?", "tu cabeza puede estar como si hubieras tomado"),
        ("39 PERSONAS", "trabajadores del transporte y militares"),
        ("28 HORAS SIN DORMIR", "con pruebas de reflejos y precisión cada tanto"),
        ("OTRO DÍA: CON ALCOHOL", "las mismas pruebas, pero tomando"),
        ("17 A 19 HORAS DESPIERTO", "rindieron igual o peor que con 0,05% de alcohol"),
        ("LEVANTARTE A LAS 6...", "y seguir despierto hasta la 1 de la mañana"),
        ("EL TRUCO PARA FRENAR", "si estás despierto hace 17 h, no manejes"),
    ]),
    (2, "NO TE DAS CUENTA", vis_debt, "Van Dongen et al., Sleep (2003) · vía Science News", [
        ("¿6 HORAS TE ALCANZAN?", "muchos dicen \"yo ya me acostumbré\""),
        ("48 VOLUNTARIOS", "de 21 a 38 años, en un laboratorio"),
        ("8, 6 O 4 HORAS POR NOCHE", "durante 2 semanas seguidas"),
        ("OTRO GRUPO: SIN DORMIR", "3 días seguidos despiertos"),
        ("6 H = 2 DÍAS SIN DORMIR", "a las 2 semanas, rendían como ellos al día 2"),
        ("Y NO SE DABAN CUENTA", "decían que tenían apenas un poco de sueño"),
        ("EL TRUCO PARA FRENAR", "contá tus horas: no te fíes del \"estoy bien\""),
    ]),
    (3, "TE DA MÁS HAMBRE", shifted(vis_hunger, hook_hunger), "Spiegel et al., Annals of Internal Medicine (2004) · U. de Chicago", [
        ("¿DORMISTE MAL Y TENÉS HAMBRE?", "no es casualidad"),
        ("12 JÓVENES SANOS", "varones de unos 20 años, en la U. de Chicago"),
        ("2 NOCHES DE 4 HORAS", "y en otra etapa, 2 noches de 10 h en la cama"),
        ("\"YA ESTOY LLENO\": -18%", "la leptina, la hormona que te frena, bajó"),
        ("\"TENGO HAMBRE\": +28%", "la grelina, la que te pide comer, subió"),
        ("24% MÁS HAMBRE", "y más ganas de dulces, cosas saladas y harinas"),
        ("EL TRUCO PARA FRENAR", "si dormiste poco, ese hambre puede ser sueño"),
    ]),
    (4, "TE RESFRIÁS MÁS", shifted(vis_cold, hook_cold), "Prather et al., Sleep (2015) · UCSF y Carnegie Mellon", [
        ("¿TE AGARRÁS TODO RESFRÍO?", "puede tener que ver con cuánto dormís"),
        ("164 VOLUNTARIOS", "un sensor en la muñeca midió su sueño 1 semana"),
        ("GOTAS CON VIRUS", "de resfrío, en la nariz, a propósito"),
        ("UNA SEMANA EN UN HOTEL", "les revisaban todos los días si se enfermaban"),
        ("MENOS DE 6 H: 4,2 VECES", "más probable resfriarse que durmiendo +7 h"),
        ("MENOS DE 5 H: 4,5 VECES", "y era sueño medido, no lo que ellos decían"),
        ("EL TRUCO PARA FRENAR", "con resfríos dando vuelta, dormí 7 horas"),
    ]),
    (5, "TE CIERRA A LA GENTE", vis_space, "Ben Simon y Walker, Nature Communications (2018) · UC Berkeley", [
        ("¿DORMISTE MAL Y TE AISLÁS?", "dormir poco te cierra a los demás"),
        ("18 JÓVENES SANOS", "una vez descansados y otra vez sin dormir"),
        ("ALGUIEN SE LES ACERCA", "en video: apretaban stop si estaba muy cerca"),
        ("SIN DORMIR: MÁS LEJOS", "lo frenaban entre 18% y 60% más lejos"),
        ("+1.000 DESCONOCIDOS", "los miraron en video sin saber nada"),
        ("LOS VIERON MÁS SOLOS", "y tras 1 minuto, ellos se sintieron más aislados"),
        ("EL TRUCO PARA FRENAR", "dormí antes de juzgar; si sigue, hablá con alguien"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_sleep(n, title, beats, vis, src, t0, dur):
    """chapter() del motor con tarjeta propia: luna que se apaga y 'cosa n de 5'."""
    _t0, _t1, base = chapter(n, title, beats, vis, src, t0, dur)
    def fn(d, t):
        lt = t - t0
        if lt < 3.0:
            p = back(prog(lt, 0.0, 0.3))
            if p > 0.02:
                moon(d, 960 - 260, 400, 120 * p, mix(Y, GRIS, prog(lt, 0.6, 1.8)), K)
                text_c(d, 990 + 70, 420, f"#{n}", "A", 250, Y, scale=p)
                zzz(d, 960 - 200, 330, lt, G)
            pop_fit(d, lt, 0.45, 960, 720, title, 130, C, 1700)
            slide_fit(d, lt, 0.8, 960, 840, f"cosa {n} de 5", 44, G, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 340, "DORMIR POCO...", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 500 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 360, "¿CUÁNTAS HORAS DORMISTE?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 500, "contalo en los comentarios · si dormís mal seguido, consultá", 48, C, 1500)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo a quien dice \"yo con 5 horas estoy bien\"", 40, G, 1500)
    else:
        l3 = lt - 6.0
        e = back(prog(l3, 0, 0.35))
        if e > 0.02: warning(d, 960, 330, 260 * e)
        pop_fit(d, l3, 0.2, 960, 640, "NO DIGAS QUE NO TE AVISÉ", 140, Y, 1700)

SCENES_EP = [(0, CH_T0, intro)]
for k, (n, title, vis, src, beats) in enumerate(CH):
    SCENES_EP.append(chapter_sleep(n, title, beats, vis, src, CH_T0 + k * CH_DUR, CH_DUR))
SCENES_EP.append((CH_T0 + 5 * CH_DUR, DUR_TOTAL + 0.01, outro_largo))

# ---------- sonidos ----------
ev(0.15, "pop"); ev(0.7, "tap")
for k in range(6): ev(1.3 + k * 0.45, "tick", 0.6)
ev(4.0, "stamp")
ev(8.0, "pop", -0.2); ev(8.35, "thump", 0.2)
for k in range(5): ev(8.9 + k * 0.25, "tap", (k - 2) * 0.3)
ev(10.4, "tap")
for k in range(5):
    t0 = CH_T0 + k * CH_DUR
    ev(t0 - 0.14, "whoosh")
    chapter_sounds(t0, 7, CH_DUR)
def V(k): return CH_T0 + k * CH_DUR + 3.0
# 1 alcohol: reloj (tick), vaso (shimmer), = (thump), día (tick), volante prohibido (stamp)
v = V(0) + 4
for k in range(12): ev(v + 4.0 + k * 0.3, "tick", 0.4)
ev(v + 8.3, "shimmer", -0.3); ev(v + 12.1, "pop", -0.4); ev(v + 12.6, "pop", 0.4); ev(v + 13.0, "thump")
for k in range(8): ev(v + 16.3 + k * 0.33, "tick", -0.3 + k * 0.08)
ev(v + 18.6, "ding", 0.4); ev(v + 20.2, "pop"); ev(v + 20.8, "stamp")
# 2 deuda: camas (pop), líneas (swipe), punteada (tick), sello, globito
v = V(1)
for k in range(3): ev(v + 0.3 + k * 0.35, "pop", (k - 1) * 0.5)
ev(v + 8.3, "swipe", -0.3)
for k in range(6): ev(v + 12.2 + k * 0.13, "tick", 0.2)
ev(v + 16.2, "stamp"); ev(v + 20.2, "pop", 0.3)
# 3 hambre: reloj (tick), termómetros (thump), plato (tick + thump), antojos (pop)
v = V(2) + 4
for k in range(5): ev(v + 4.2 + k * 0.3, "tick", 0.4)
ev(v + 8.4, "thump", -0.4); ev(v + 12.4, "thump", 0.4)
for k in range(6): ev(v + 16.3 + k * 0.2, "tick")
ev(v + 17.6, "thump")
for k in range(3): ev(v + 20.2 + k * 0.35, "pop", (k - 1) * 0.5)
# 4 resfrío: sensor (buzz), gotas (tap), ventanas (click), barras (tick + thump), escudo (stamp)
v = V(3) + 4
ev(v + 0.3, "buzz", 0.2)
for k in range(2): ev(v + 4.0 + k * 2 + 1.05, "tap", 0.1)
for k in range(7): ev(v + 8.3 + k * 0.45, "click", 0.3)
ev(v + 12.4, "tick", -0.4); ev(v + 13.2, "tick", 0.0); ev(v + 14.0, "thump")
ev(v + 16.3, "tick", 0.4); ev(v + 17.2, "thump", 0.4); ev(v + 20.2, "stamp")
# 5 gente: personas (pop), stop (tap), etiqueta (thump), público (tap), corazón (pop)
v = V(4)
for k in range(3): ev(v + 0.3 + k * 0.2, "pop", 0.4)
ev(v + 4.3, "pop", -0.4); ev(v + 4.8, "pop", 0.4)
ev(v + 10.5, "tap", 0.3); ev(v + 13.9, "tap", 0.3)
ev(v + 14.5, "thump")
for k in range(8): ev(v + 16.1 + k * 0.25, "tap", -0.5 + k * 0.14)
ev(v + 20.3, "whoosh"); ev(v + 24.3, "pop")
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
