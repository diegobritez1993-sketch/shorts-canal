"""Video largo #13: 5 países que le pusieron freno a las pantallas de los chicos. 3:00, 16:9.
Pilar: Chicos y pantallas. Profundiza los Shorts #5 (Australia -16), #13 (celu en la escuela), #121 (Suecia),
#129 (multa a Epic) con ángulo nuevo: "qué reglas pusieron otros países y qué podés copiar en casa",
distinto del largo #4 (errores de los adultos) y del #8 (lo que sí funciona).
Datos verificados el 01/01/2027:
 1 Australia: edad mínima de 16 para redes desde el 10/12/2025; ~4,7 millones de cuentas de menores de 16
   desactivadas, eliminadas o restringidas en la primera quincena (eSafety, cifras preliminares, ene. 2026);
   10 plataformas (Facebook, Instagram, Kick, Reddit, Snapchat, Threads, TikTok, X, YouTube, Twitch);
   multas de hasta A$ 49,5 millones; algunos chicos engañaron al control de edad (AP/PBS 16/01/2026).
 2 China: NPPA, 30/08/2021 (NPR/Xinhua): menores de 18 solo pueden jugar online de 20 a 21 h viernes,
   sábado, domingo y feriados (~3 h por semana); registro con nombre real; antes (2019) hasta 90 min por día.
 3 Suecia: Agencia de Salud Pública (Folkhälsomyndigheten), sept. 2024 (Euronews 03/09/2024): menores de 2 sin
   pantallas ni medios digitales; 2-5 máx. 1 h/día; 6-12 máx. 1-2 h; 13-18 máx. 2-3 h; celus y tablets fuera
   de la pieza a la noche.
 4 Brasil: Lei 15.100, 13/01/2025 (Planalto; Agência Senado 14/01/2025): prohibido el uso de aparatos
   electrónicos portátiles por estudiantes durante la clase, el recreo o los intervalos, en toda la educación
   básica (pública y privada); en el aula se permite con fines pedagógicos; excepciones: accesibilidad,
   inclusión, salud, derechos fundamentales, peligro/necesidad/fuerza mayor.
 5 Reino Unido: Children's Code (ICO), plenamente vigente en sept. 2021 (ICO 2022): YouTube apagó el autoplay
   por defecto y activó recordatorios de pausa y de hora de dormir para menores de 18; Instagram: cuentas de
   menores de 16 privadas por defecto; TikTok: sin notificaciones push después de las 21 h (13-15) y 22 h (16-17);
   91 cambios en 6 plataformas (The Guardian 28/03/2024).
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

def lock(d, cx, cy, s, col=Y):
    d.arc([S(cx - s * 0.3), S(cy - s * 0.75), S(cx + s * 0.3), S(cy - s * 0.05)], 180, 360, fill=col, width=SI(s * 0.12))
    d.line([S(cx - s * 0.3), S(cy - s * 0.4), S(cx - s * 0.3), S(cy - s * 0.1)], fill=col, width=SI(s * 0.12))
    d.line([S(cx + s * 0.3), S(cy - s * 0.4), S(cx + s * 0.3), S(cy - s * 0.1)], fill=col, width=SI(s * 0.12))
    rrect(d, cx - s * 0.45, cy - s * 0.15, cx + s * 0.45, cy + s * 0.5, s * 0.08, fill=col)
    circle(d, cx, cy + s * 0.15, s * 0.08, fill=K)

def gamepad(d, cx, cy, s, col=C, ink=K):
    circle(d, cx - s * 0.38, cy + s * 0.05, s * 0.28, fill=col)
    circle(d, cx + s * 0.38, cy + s * 0.05, s * 0.28, fill=col)
    rrect(d, cx - s * 0.45, cy - s * 0.23, cx + s * 0.45, cy + s * 0.2, s * 0.15, fill=col)
    d.rectangle([S(cx - s * 0.46), S(cy - s * 0.03), S(cx - s * 0.3), S(cy + s * 0.03)], fill=ink)
    d.rectangle([S(cx - s * 0.41), S(cy - s * 0.08), S(cx - s * 0.35), S(cy + s * 0.08)], fill=ink)
    circle(d, cx + s * 0.32, cy - s * 0.03, s * 0.045, fill=ink)
    circle(d, cx + s * 0.44, cy + s * 0.07, s * 0.045, fill=ink)

def bed(d, cx, cy, w, col=BLUE):
    rrect(d, cx - w / 2, cy - w * 0.12, cx + w / 2, cy + w * 0.08, 14, fill=col)
    rrect(d, cx - w / 2 - 14, cy - w * 0.35, cx - w / 2 + 16, cy + w * 0.2, 8, fill=C)
    rrect(d, cx - w / 2 + 24, cy - w * 0.2, cx - w / 2 + w * 0.28, cy - w * 0.1, 18, fill=C)
    d.rectangle([S(cx + w / 2 - 16), S(cy), S(cx + w / 2), S(cy + w * 0.2)], fill=C)

def coin(d, cx, cy, r, col=Y):
    circle(d, cx, cy, r, fill=col, outline=mix(col, K, 0.35), width=SI(r * 0.12))
    text_c(d, cx, cy, "$", "A", r * 1.1, mix(col, K, 0.45), bg=col)

def chip(d, cx, cy, txt, col, q=1.0, w=260):
    if q <= 0.02: return
    rrect(d, cx - w / 2 * q, cy - 38 * q, cx + w / 2 * q, cy + 38 * q, 38 * q, fill=K2, outline=col, width=4)
    text_c(d, cx + 24, cy, txt, "Bold", 32, C, scale=q, bg=K2)
    check(d, cx - w / 2 + 38, cy, 30 * q, col)

# ---------- intro (0-12) ----------
def intro(d, t):
    if t < 8:
        # fila de celus que se van apagando con un "prohibido"
        for k in range(5):
            x = 960 + (k - 2) * 230
            p = back(prog(t, 0.05 + k * 0.08, 0.3))
            if p > 0.02:
                phone(d, x, 240, 120 * p, 210 * p, body=mix(K2, BLUE, 0.35 * (1 - prog(t, 1.2 + k * 0.2, 0.3))))
            if t > 1.2 + k * 0.2:
                ban(d, x, 240, 80, ease_out(prog(t, 1.2 + k * 0.2, 0.25)), width=12)
        pop_fit(d, t, 0.3, 960, 520, "¿PROHIBIR EL CELU A LOS CHICOS?", 118, C, 1780)
        slide_fit(d, t, 0.8, 960, 650, "algunos países ya lo hicieron... y cada uno a su manera", 50, C, 1650)
        if t >= 4:
            p = prog(t, 4.0, 0.22)
            sc = lerp(2.2, 1.0, ease_out(p)); sx, sy = shake(t, 4.2, 0.35, 16)
            rrect(d, 960 - 660 * sc + sx, 850 - 80 * sc + sy, 960 + 660 * sc + sx, 850 + 80 * sc + sy, 30 * sc, fill=Y)
            text_c(d, 960 + sx, 847 + sy, "EL MUNDO YA ESTÁ FRENANDO", "A", 96, K, scale=sc, bg=Y)
    else:
        lt = t - 8
        pop_fit(d, lt, 0.05, 960, 340, "5 PAÍSES QUE LE PUSIERON", 125, C, 1750)
        pop_fit(d, lt, 0.35, 960, 490, "FRENO A LAS PANTALLAS", 125, Y, 1750)
        for k, code in enumerate(["AUS", "CHN", "SWE", "BRA", "UK"]):
            p = back(prog(lt, 0.9 + k * 0.25, 0.3))
            if p > 0.02:
                cx = 960 + (k - 2) * 200
                circle(d, cx, 700, 72 * p, fill=K2, outline=Y, width=6)
                text_c(d, cx, 700, code, "A", 46, C, scale=p, bg=K2)
        slide_fit(d, lt, 2.4, 960, 880, "y lo que podés copiar en tu casa, sin esperar ninguna ley", 44, C, 1600)

# ---------- visuales ----------
def vis_aus(d, lt, cx, cy):
    """Celu con 9 apps genéricas que se van bloqueando (16+) + contador de cuentas; luego multa en monedas. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        px, py = cx - 190, cy - 30
        phone(d, px, py, 330, 600)
        cols = [(255, 90, 120), BLUE, GREEN, (190, 110, 255), R, (255, 160, 40), (60, 200, 210), Y, (230, 230, 230)]
        n = int(clamp((c - 0.6) / 3.6) * 9.99)
        for i in range(9):
            r_, c_ = divmod(i, 3)
            x = px - 95 + c_ * 95; y = py - 150 + r_ * 110
            col = cols[i] if i >= n else (70, 70, 70)
            rrect(d, x - 36, y - 36, x + 36, y + 36, 16, fill=col)
            if i < n:
                lock(d, x, y + 2, 44, C)
        if c > 0.3:
            p = back(prog(c, 0.3, 0.35))
            circle(d, px + 140, py - 280, 62 * p, fill=R)
            text_c(d, px + 140, py - 280, "16+", "A", 50, C, scale=p, bg=R)
        num = int(ease_out(prog(c, 0.8, 4.0)) * 4700000)
        text_c(d, cx + 230, cy - 60, fmt_num(num), "A", 76, Y)
        text_c(d, cx + 230, cy + 20, "CUENTAS", "A", 50, C)
        text_c(d, cx + 230, cy + 75, "de menores de 16", "SemiBold", 32, G)
        text_c(d, cx, cy + 340, "cerradas o limitadas en los primeros días", "SemiBold", 34, G)
    else:
        cc = c - 6.0
        for k in range(8):
            p = back(prog(cc, 0.1 + k * 0.12, 0.3))
            if p > 0.02:
                coin(d, cx - 250 + (k % 2) * 30, cy + 160 - k * 38, 80 * p)
        pop_fit(d, cc, 0.9, cx + 170, cy - 60, "HASTA", 60, C, 400)
        pop_fit(d, cc, 1.2, cx + 170, cy + 40, "A$ 49,5 M", 96, Y, 480)
        slide_fit(d, cc, 1.6, cx + 170, cy + 130, "de multa por plataforma", 34, C, 440)
        text_c(d, cx, cy + 340, "la multa es para la app, no para la familia", "SemiBold", 34, G)

def vis_china(d, lt, cx, cy):
    """Semana de 7 días: L-J con candado, V-S-D con un reloj que llena solo 1 hora (20-21 h). Luego 1+1+1 = 3 H. Ciclo 10 s."""
    c = lt % 10.0
    days = ["L", "M", "M", "J", "V", "S", "D"]
    if c < 6.5:
        gp = back(prog(c, 0.1, 0.35))
        if gp > 0.02: gamepad(d, cx, cy - 250, 190 * gp, C)
        for i, dl in enumerate(days):
            x = cx - 360 + i * 120; y = cy + 20
            q = back(prog(c, 0.6 + i * 0.25, 0.3))
            if q <= 0.02: continue
            play = i >= 4
            rrect(d, x - 52, y - 90, x + 52, y + 90, 16, fill=K2, outline=Y if play else GRIS, width=4)
            text_c(d, x, y - 125, dl, "A", 44, Y if play else C)
            if play:
                pr = ease_out(prog(c, 2.6 + (i - 4) * 0.6, 0.8))
                circle(d, x, y, 40, fill=K, outline=C, width=4)
                if pr > 0:
                    d.pieslice([S(x - 34), S(y - 34), S(x + 34), S(y + 34)], -90 + 240, -90 + 240 + 30 * pr, fill=Y)
                text_c(d, x, y + 62, "20-21", "Bold", 24, C, bg=K2)
            else:
                lock(d, x, y + 10, 60 * q, (110, 110, 110))
        text_c(d, cx, cy + 250, "juegos online, menores de 18", "SemiBold", 36, C)
        text_c(d, cx, cy + 330, "(y la misma hora en los feriados)", "SemiBold", 34, G)
    else:
        cc = c - 6.5
        for k in range(3):
            p = back(prog(cc, 0.1 + k * 0.3, 0.3))
            if p > 0.02:
                x = cx - 300 + k * 200
                circle(d, x, cy - 100, 70 * p, fill=Y)
                text_c(d, x, cy - 100, "1 H", "A", 50, K, scale=p, bg=Y)
                if k < 2: text_c(d, x + 100, cy - 100, "+", "A", 70, C)
        pop_fit(d, cc, 1.1, cx + 330, cy - 100, "= 3 H", 90, Y, 260)
        slide_fit(d, cc, 1.5, cx, cy + 100, "por semana, como máximo", 46, C, 800)
        text_c(d, cx, cy + 330, "antes (2019) eran hasta 90 minutos por día", "SemiBold", 34, G)

def vis_suecia(d, lt, cx, cy):
    """Barras del máximo por edad (0, 1, 2, 3 h) con 'prohibido' en bebés; luego la pieza de noche sin celu. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        base = cy + 200
        labs = ["0-2", "2-5", "6-12", "13-18"]
        vals = [0, 1, 2, 3]
        txt = ["0", "1 H", "2 H", "3 H"]
        for k in range(4):
            x = cx - 300 + k * 200
            ff = ease_out(prog(c, 0.3 + k * 0.5, 0.8))
            hh = 130 * vals[k] * ff
            if vals[k]:
                rrect(d, x - 65, base - hh, x + 65, base, 14, fill=mix(Y, R, 0.0) if k else GRIS)
                if ff > 0.3: text_c(d, x, base - hh - 45, txt[k], "A", 60, Y)
            else:
                if ff > 0.05:
                    phone(d, x, base - 80, 70, 120)
                    ban(d, x, base - 80, 75, ff, width=12)
            text_c(d, x, base + 50, labs[k], "A", 48, C)
        text_c(d, cx, base + 105, "años", "SemiBold", 32, G)
        text_c(d, cx, cy - 330, "MÁXIMO POR DÍA", "A", 56, C)
    else:
        cc = c - 6.0
        # pieza: cama, luna; el celu sale por la puerta
        d.rectangle([S(cx - 400), S(cy - 250), S(cx + 180), S(cy + 250)], outline=GRIS, width=SI(6))
        rrect(d, cx + 180, cy - 90, cx + 190, cy + 250, 2, fill=K)
        moon(d, cx - 280, cy - 150, 50, Y, K)
        bed(d, cx - 120, cy + 130, 380)
        zzz(d, cx - 120, cy - 20, cc, C)
        q = ease_in_out(prog(cc, 0.4, 1.6))
        phx = lerp(cx + 60, cx + 330, q)
        phone(d, phx, cy + 40, 90, 160)
        if q >= 1:
            d.line([S(cx + 330), S(cy + 120), S(cx + 330), S(cy + 240)], fill=C, width=SI(6))
            rrect(d, cx + 305, cy + 235, cx + 355, cy + 265, 6, fill=C)
            pop_fit(d, cc, 2.1, cx + 300, cy - 180, "AFUERA", 60, GREEN, 300)
        text_c(d, cx, cy + 340, "de noche, celu y tablet fuera de la pieza", "SemiBold", 34, G)

def vis_brasil(d, lt, cx, cy):
    """Jornada escolar AULA · RECREO · AULA: un celu intenta entrar a cada bloque y queda tachado; luego la caja
    de celus y las excepciones. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.0:
        b = back(prog(c, 0.1, 0.35))
        if b > 0.02: bell(d, cx, cy - 280, 120 * b, Y)
        blocks = [("AULA", BLUE), ("RECREO", GREEN), ("AULA", BLUE)]
        for k, (lab, col) in enumerate(blocks):
            x = cx - 280 + k * 280
            q = back(prog(c, 0.5 + k * 0.3, 0.3))
            if q <= 0.02: continue
            rrect(d, x - 125 * q, cy - 90 * q, x + 125 * q, cy + 160 * q, 20, fill=K2, outline=col, width=5)
            text_c(d, x, cy - 50, lab, "A", 52, col, scale=q, bg=K2)
            tb = 2.0 + k * 1.0
            if c > tb:
                phone(d, x, cy + 60, 70, 120)
                ban(d, x, cy + 60, 75, ease_out(prog(c, tb + 0.2, 0.3)), width=12)
        text_c(d, cx, cy + 300, "desde el jardín hasta la secundaria", "SemiBold", 36, C)
        text_c(d, cx, cy + 350, "escuelas públicas y privadas", "SemiBold", 32, G)
    else:
        cc = c - 6.0
        # caja de celus
        bx, by = cx - 230, cy + 60
        q = ease_in(prog(cc, 0.2, 0.6)) if 'ease_in' in globals() else prog(cc, 0.2, 0.6) ** 2
        phone(d, bx, lerp(by - 300, by - 40, q), 80, 140)
        rrect(d, bx - 150, by - 40, bx + 150, by + 170, 16, fill=(150, 100, 50))
        text_c(d, bx, by + 60, "CELUS", "A", 52, C, bg=(150, 100, 50))
        for k, (lab, col) in enumerate([("PARA LA CLASE", Y), ("SALUD", GREEN), ("EMERGENCIA", R)]):
            chip(d, cx + 190, cy - 150 + k * 110, lab, col, back(prog(cc, 1.0 + k * 0.35, 0.3)), w=400)
        pop_fit(d, cc, 0.9, cx + 200, cy - 280, "SALVO:", 54, C, 300)
        text_c(d, cx, cy + 330, "excepciones que pone la misma ley", "SemiBold", 34, G)

def vis_uk(d, lt, cx, cy):
    """Pantalla de ajustes: 4 interruptores que la ley obligó a cambiar; luego contador de 91 cambios. Ciclo 10 s."""
    c = lt % 10.0
    if c < 6.5:
        rows = [("Autoplay", 1, 0, "apagado por defecto"), ("Cuenta privada", 0, 1, "menores de 16"),
                ("Avisos de noche", 1, 0, "13 a 15: nada tras las 21 h"), ("Recordar pausa", 0, 1, "y hora de dormir")]
        text_c(d, cx, cy - 330, "AJUSTES PARA MENORES", "A", 50, C)
        for k, (lab, a, b_, sub) in enumerate(rows):
            p = ease_in_out(prog(c, 1.0 + k * 0.9, 0.4))
            q = lerp(a, b_, p)
            toggle_row(d, cx - 410, cy - 270 + k * 148, lab, q, sub=(sub if p > 0.5 else " ") if b_ else None, w=820, h=130)
        text_c(d, cx, cy + 355, "lo cambiaron las apps, no los padres", "SemiBold", 34, G)
    else:
        cc = c - 6.5
        n = int(ease_out(prog(cc, 0.1, 1.8)) * 91)
        text_c(d, cx, cy - 100, str(n), "A", 260, Y)
        pop_fit(d, cc, 0.4, cx, cy + 80, "CAMBIOS", 90, C, 600)
        slide_fit(d, cc, 0.8, cx, cy + 180, "en 6 plataformas", 52, C, 600)
        text_c(d, cx, cy + 330, "relevamiento publicado en 2024", "SemiBold", 34, G)

# ---------- capítulos ----------
CH = [
    (1, "AUSTRALIA: REDES A LOS 16", vis_aus, "eSafety Commissioner (ene. 2026) · AP/PBS News 16/01/2026", [
        ("¿TU HIJO TIENE REDES?", "en Australia, antes de los 16 ya no se puede"),
        ("DESDE EL 10/12/2025", "rige la edad mínima de 16 años para redes"),
        ("10 PLATAFORMAS", "TikTok, Instagram, YouTube, Snapchat, X y más"),
        ("4,7 MILLONES", "de cuentas de menores, cerradas o limitadas"),
        ("MULTAS MILLONARIAS", "hasta 49,5 millones de dólares australianos"),
        ("NO ES PERFECTO", "algunos chicos lograron engañar al control"),
        ("EL TRUCO EN CASA", "acordá con tu hijo a qué edad abre cada red"),
    ]),
    (2, "CHINA: 3 HORAS POR SEMANA", vis_china, "NPPA de China vía NPR y Xinhua (30/08/2021)", [
        ("¿CUÁNTO JUEGA TU HIJO?", "en China lo decide una regla nacional"),
        ("AGOSTO DE 2021", "límite a los juegos online de menores de 18"),
        ("SOLO DE 20 A 21 H", "viernes, sábado y domingo"),
        ("FERIADOS, IGUAL", "una sola hora, de 20 a 21"),
        ("3 HORAS POR SEMANA", "antes eran hasta 90 minutos por día"),
        ("CON NOMBRE REAL", "las empresas deben identificar a cada jugador"),
        ("EL TRUCO EN CASA", "horario fijo para jugar, no \"un ratito más\""),
    ]),
    (3, "SUECIA: TIEMPO POR EDAD", vis_suecia, "Agencia de Salud Pública de Suecia (sept. 2024) · Euronews 03/09/2024", [
        ("¿CUÁNTO ES DEMASIADO?", "Suecia puso números por edad"),
        ("MENOS DE 2: NADA", "ninguna pantalla ni medio digital"),
        ("DE 2 A 5: 1 HORA", "como máximo por día"),
        ("DE 6 A 12: 1 A 2 H", "como máximo por día"),
        ("DE 13 A 18: 2 A 3 H", "como máximo por día"),
        ("DE NOCHE, AFUERA", "celus y tablets fuera de la pieza para dormir"),
        ("EL TRUCO EN CASA", "cargá los celus de todos fuera de las piezas"),
    ]),
    (4, "BRASIL: NI EN EL RECREO", vis_brasil, "Lei 15.100/2025 (Planalto) · Agência Senado 14/01/2025", [
        ("¿CELU EN EL RECREO?", "en Brasil, desde 2025, ya no"),
        ("LEY 15.100", "firmada el 13 de enero de 2025"),
        ("CLASE, RECREO Y PAUSAS", "el celu no se usa en toda la jornada"),
        ("DEL JARDÍN AL SECUNDARIO", "en escuelas públicas y privadas"),
        ("SALVO PARA APRENDER", "si el profe lo pide para la clase, se puede"),
        ("Y SI HACE FALTA", "por salud, accesibilidad o emergencia"),
        ("EL TRUCO EN CASA", "comidas sin celu: para chicos y para grandes"),
    ]),
    (5, "REINO UNIDO: APPS SEGURAS", vis_uk, "ICO, Reino Unido (2022) · The Guardian 28/03/2024", [
        ("¿Y SI CAMBIAN LAS APPS?", "el Reino Unido les exigió diseño para chicos"),
        ("DESDE SEPTIEMBRE 2021", "rige el \"Código de los niños\""),
        ("AUTOPLAY APAGADO", "YouTube lo apagó por defecto para menores"),
        ("CUENTAS PRIVADAS", "Instagram: privada de entrada para menores de 16"),
        ("SIN AVISOS DE NOCHE", "TikTok: nada después de las 21 h (13 a 15 años)"),
        ("91 CAMBIOS", "en 6 plataformas, según un relevamiento de 2024"),
        ("EL TRUCO EN CASA", "revisá sus ajustes: privada y sin avisos de noche"),
    ]),
]
CH_T0 = 12.0
CH_DUR = 32.0

def chapter_m(n, title, beats, vis, src, t0, dur):
    """Igual que chapter() del motor, pero la tarjeta dice 'país n de 5'."""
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
            slide_fit(d, lt, 0.8, 960, 820, f"país {n} de 5", 44, G, 800)
            return
        base(d, t)
    return (_t0, _t1, fn)

def outro_largo(d, t):
    lt = t - (CH_T0 + 5 * CH_DUR)       # 172
    if lt < 3.6:
        pop_fit(d, lt, 0.05, 960, 360, "LOS 5 FRENOS", 120, C, 1700)
        for k, (n, title, *_r) in enumerate(CH):
            p = back(prog(lt, 0.5 + k * 0.2, 0.3))
            if p > 0.02:
                text_fit(d, 960, 520 + k * 90, f"{n}. {title}", "A", 70, Y, 1400, scale=p)
    elif lt < 6.0:
        l2 = lt - 3.6
        pop_fit(d, l2, 0.05, 960, 380, "¿CUÁL QUERÉS EN TU PAÍS?", 130, Y, 1700)
        slide_fit(d, l2, 0.4, 960, 520, "contá en los comentarios: ¿la 1, 2, 3, 4 o 5?", 52, C, 1400)
        p = back(prog(l2, 0.8, 0.3))
        if p > 0.02:
            rrect(d, 960 - 330 * p, 670 - 70 * p, 960 + 330 * p, 670 + 70 * p, 70 * p, fill=R)
            text_c(d, 960, 667, "SUSCRIBITE", "A", 90, C, scale=p, bg=R)
        slide_fit(d, l2, 1.2, 960, 860, "y mandáselo al grupo de padres del cole", 40, G, 1500)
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
for k in range(5): ev(0.05 + k * 0.08, "pop", (k - 2) * 0.3)
ev(0.3, "thump")
for k in range(5): ev(1.2 + k * 0.2, "click", (k - 2) * 0.3)
ev(0.8, "tap"); ev(4.0, "stamp")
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
# 1 Australia: 16+ (pop), candados (click), contador (tick), monedas (tap), multa (stamp)
for tb in cycles(0):
    ev(tb + 0.3, "pop", -0.3)
    for k in range(9): ev(tb + 0.6 + k * 0.4, "click", -0.4 + (k % 3) * 0.2)
    ev(tb + 4.8, "ding", 0.3)
    for k in range(8): ev(tb + 6.1 + k * 0.12, "tap", -0.3)
    ev(tb + 7.2, "stamp", 0.2)
# 2 China: días (tick), candados (click), relojes (tick), 1+1+1 (pop), = 3 H (thump)
for tb in cycles(1):
    ev(tb + 0.1, "pop")
    for k in range(7): ev(tb + 0.6 + k * 0.25, "click" if k < 4 else "tap", -0.4 + k * 0.13)
    for k in range(3): ev(tb + 2.6 + k * 0.6, "ding", 0.1 * k)
    for k in range(3): ev(tb + 6.6 + k * 0.3, "pop", -0.3 + k * 0.3)
    ev(tb + 7.6, "thump")
# 3 Suecia: barras (swipe), prohibido (buzz), celu sale (whoosh), AFUERA (ding)
for tb in cycles(2):
    ev(tb + 0.3, "buzz", -0.4)
    for k in range(3): ev(tb + 0.8 + k * 0.5, "tap", -0.1 + k * 0.2)
    ev(tb + 6.4, "rustle", 0.3); ev(tb + 8.0, "click", 0.4); ev(tb + 8.1, "ding", 0.3)
# 4 Brasil: campana (ding x3), bloques (pop), tachados (thump), caja (thump), excepciones (toggle)
for tb in cycles(3):
    for k in range(3): ev(tb + 0.1 + k * 0.15, "ding", 0.0)
    for k in range(3): ev(tb + 0.5 + k * 0.3, "pop", -0.3 + k * 0.3); ev(tb + 2.2 + k * 1.0, "thump", -0.3 + k * 0.3)
    ev(tb + 6.8, "thump", -0.3)
    for k in range(3): ev(tb + 7.0 + k * 0.35, "toggle", 0.3)
# 5 Reino Unido: interruptores (toggle), contador (tick), CAMBIOS (stamp)
for tb in cycles(4):
    for k in range(4): ev(tb + 1.0 + k * 0.9, "toggle", 0.1 * k)
    for k in range(10): ev(tb + 6.6 + k * 0.17, "tick", 0.0)
    ev(tb + 6.9, "stamp")
to = CH_T0 + 5 * CH_DUR
ev(to - 0.14, "whoosh"); ev(to + 0.05, "pop")
for k in range(5): ev(to + 0.5 + k * 0.2, "tap", (k - 2) * 0.3)
ev(to + 3.6, "pop"); ev(to + 4.4, "thump"); ev(to + 6.0, "pop"); ev(to + 6.2, "stamp"); ev(to + 7.0, "click")

if __name__ == "__main__":
    main(SCENES_EP, DUR_TOTAL)
