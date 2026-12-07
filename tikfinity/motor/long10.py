import sys, os
from engine import Scene, render_scene

IMG = {"config": "1793722086379_image.png", "trans": "transacciones.png", "gal": "galeria.png",
       "tuto": "tutoriales_video.png", "viewers": "viewers.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
B_ALL = (6, 180, 66, 710)
B_COM = (6, 180, 66, 248)
B_CFG = (6, 256, 66, 324)
B_SUP = (6, 332, 66, 400)
B_ACC = (6, 408, 66, 476)
B_SON = (6, 484, 66, 552)
B_CHA = (6, 560, 66, 628)
B_PTS = (6, 636, 66, 702)
T_SEARCH = (78, 121, 316, 161)
T_CONN = (415, 121, 616, 161)
T_MIGR = (330, 84, 692, 108)
T_DESK = (347, 188, 1016, 221)
I_HDR = (76, 186, 316, 216)
I_TOP = (100, 224, 316, 380)
I_BOT = (100, 384, 316, 540)
I_TRANS = (325, 298, 988, 568)
V_LINKS = (702, 182, 953, 552)
V_VIDEO = (308, 243, 650, 523)
C_HDR = (76, 186, 311, 217)
C_BASIC = (100, 224, 311, 347)
C_CONN = (100, 352, 311, 443)
C_MORE = (100, 478, 311, 638)
C_RESET = (100, 447, 311, 476)
C_IMPORT = (100, 575, 311, 605)
G_GAL = (76, 186, 316, 217)
G_TOP = (76, 224, 316, 345)
G_BOT = (76, 350, 316, 545)
G_PRO = (268, 268, 310, 342)
G_HELP = (80, 688, 316, 703)
G_PRO_BTN = (76, 637, 316, 677)
M_LIST = (96, 262, 300, 625)
M_PANEL = (348, 290, 1016, 455)
M_TEST = (838, 418, 941, 455)

S = [
    {"kind": "title", "kicker": "PARA PRINCIPIANTES", "lines": ["El menú de", "TikFinity"],
     "sub": "Dónde está cada cosa, sección por sección (2026)", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "El recorrido", "dur": 11.0,
     "items": ["La barra de íconos", "Lo de arriba de todo", "Inicio y sus atajos",
               "Configuración", "Superposiciones y metas", "Dónde pedir ayuda"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.8, 1.4, 2.0, 2.6, 3.2, 3.8]},
    shot("trans", "1 · LA BARRA", "Los íconos de la izquierda", [
        (B_ALL, "Cada ícono abre una sección. Arriba, lo que más vas a usar.", 5.0),
        (B_COM, "Comenzar: la pantalla de inicio de TikFinity.", 4.5),
        (B_CFG, "Configuración: tu usuario, puntos y conexiones.", 4.5),
        (B_SUP, "Superposiciones: todo lo que se ve en pantalla.", 4.5),
    ]),
    shot("trans", "1 · LA BARRA", "Y siguen…", [
        (B_ACC, "El rayo: Acciones y Eventos, el motor de las alertas.", 5.0),
        (B_SON, "Sonidos: alertas de sonido y texto a voz.", 4.5),
        (B_CHA, "«Charlar» es el Chat: comandos para tu público.", 4.5),
        (B_PTS, "El «100» («Agujas», mala traducción): los Puntos de tu canal.", 5.0),
    ], flip=True),
    shot("gal", "2 · ARRIBA", "La barra de arriba", [
        (T_SEARCH, "«Buscar»: encontrás una función sin dar vueltas.", 5.0),
        (T_CONN, "El botón rojo: Conectar a TikTok LIVE (con el live ya abierto).", 5.0),
        (T_MIGR, "El aviso del nuevo TikFinity, con «Migrar ahora».", 4.5),
        (T_DESK, "Y la app de escritorio para Windows, con funciones extra.", 4.5),
    ], flip=True),
    shot("trans", "3 · INICIO", "El menú de Inicio", [
        (I_HDR, "Tocá Comenzar y se abre «Inicio» con sus atajos.", 4.5),
        (I_TOP, "Conexión en directo, Acceso Rápido, Agencias, Lo último…", 5.0),
        (I_BOT, "…Tutoriales en video, Canales en directo y Preguntas frecuentes.", 5.0),
        (I_TRANS, "Más abajo: regalos de todo TikTok en tiempo real.", 4.5),
    ]),
    shot("tuto", "3 · INICIO", "Tutoriales adentro", [
        (V_LINKS, "«Tutoriales en video»: cómo poner alertas y el chat de voz.", 5.0),
        (V_VIDEO, "El video se mira ahí mismo, sin salir de TikFinity.", 4.5),
    ], flip=True),
    shot("config", "4 · CONFIGURACIÓN", "Tu centro de control", [
        (C_HDR, "Configuración: la primera sección que tenés que tocar.", 4.5),
        (C_BASIC, "Tu cuenta de TikTok, sistema de puntos, bono y niveles.", 5.0),
        (C_CONN, "Las conexiones: OBS, Streamer.bot y Minecraft.", 4.5),
        (C_MORE, "Y abajo: TikFinity Pro, Tu Cuenta, Import / Export y Advanced.", 5.0),
    ]),
    shot("config", "4 · OJO CON ESTOS", "Dos que casi nadie ve", [
        (C_RESET, "«Restablecer Puntos»: pone los puntos en cero. Con cuidado.", 5.0),
        (C_IMPORT, "«Import / Export Settings»: llevate tu configuración.", 5.0),
    ], flip=True),
    shot("gal", "5 · SUPERPOSICIONES", "Lo que se ve en el live", [
        (G_GAL, "Galería de Superposiciones: widgets para OBS o LIVE Studio.", 5.0),
        (G_TOP, "Metas, número de seguidores y metas de cuenta regresiva.", 4.5),
        (G_BOT, "Regalos, Últimos X, gráficas, OBS Docks y Navegador de regalos.", 5.0),
        (G_PRO, "La etiqueta PRO marca lo que es del plan pago.", 4.5),
    ]),
    shot("viewers", "5 · METAS", "Cada meta en su lugar", [
        (M_LIST, "Superposiciones de Metas: likes, shares, follows, viewers…", 5.0),
        (M_PANEL, "Cada meta: número, título y qué pasa al llegar.", 4.5),
        (M_TEST, "Y «Test» para probarla sin estar en vivo.", 4.5),
    ], flip=True),
    {"kind": "list", "title": "6 · ¿Te trabaste?", "dur": 11.0,
     "items": ["Preguntas frecuentes (en Inicio)", "Tutoriales en video (en Inicio)",
               "«Únete a…»: el Discord oficial", "Canales en directo: mirá a otros"],
     "marks": ["?", "▶", "+", "→"], "times": [0.8, 1.8, 2.8, 3.8]},
    shot("gal", "6 · AYUDA", "Abajo a la izquierda", [
        (G_HELP, "«¿Necesitar ayuda? Únete a…» (así dice): el Discord oficial.", 5.0),
        (G_PRO_BTN, "«Actualizar a PRO» siempre está ahí, pero no es obligatorio.", 5.0),
    ]),
    {"kind": "list", "title": "Resumen: tu mapa", "dur": 12.0,
     "items": ["Comenzar → inicio y ayuda", "Configuración → cuenta y conexiones",
               "Superposiciones → lo que se ve", "Rayo → Acciones y Eventos",
               "Sonidos → alertas y TTS", "Charlar → comandos del chat"],
     "marks": ["✓"] * 6, "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "¿Y VOS?", "lines": ["¿Qué sección", "te confunde?"],
     "sub": "Contame en los comentarios y suscribite para más TikFinity", "dur": 8.0, "fade_out": 0.8},
]
LABEL = "TikFinity · El menú explicado"
W, H = 1920, 1080

def timeline():
    t, out = 0.0, []
    for s in S:
        out.append(t); t += s["dur"]
    return out, t

if __name__ == "__main__":
    starts, total = timeline()
    if sys.argv[1:] == ["info"]:
        for i, s in enumerate(S): print(i, round(starts[i], 1), s.get("title") or s.get("kicker"))
        print("total", total); sys.exit()
    for i in [int(a) for a in sys.argv[1:]]:
        out = f"/home/claude/build/l10_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
