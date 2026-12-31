import sys, os
from engine import Scene, render_scene

IMG = {"inicio": "1793722010486_image.png", "error": "1793722108699_image.png",
       "gal": "galeria.png", "shares": "shares.png", "config": "1793722086379_image.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

def mito(n, l1, l2, dur=3.6):
    return {"kind": "title", "kicker": f"MITO {n}", "lines": [l1, l2], "sub": "¿Mito o verdad?", "dur": dur}

# recuadros (captura original 1024x768)
I_PRO = (76, 637, 316, 678)
I_CONN_TXT = (364, 242, 1016, 268)
I_CONN_BTN = (366, 284, 547, 322)
I_TOPBTN = (408, 121, 616, 160)
E_NOPUEDO = (322, 286, 836, 324)
E_INICIA = (322, 343, 836, 364)
E_CONFIG = (322, 362, 836, 382)
G_OBS = (344, 292, 1016, 331)
G_LIVE = (344, 350, 1016, 375)
G_DESK = (347, 188, 1016, 221)
SH_MENUPRO = (92, 262, 292, 622)
SH_TEST = (687, 491, 936, 529)
C_USER = (612, 403, 948, 438)
C_MENU = (96, 224, 312, 636)

S = [
    {"kind": "title", "kicker": "MITO O VERDAD", "lines": ["6 MITOS de", "TikFinity"],
     "sub": "Cosas que casi todos creen… y no son así", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Los 6 mitos", "dur": 10.5,
     "items": ["«TikFinity es pago»", "«Lo conecto antes del live»", "«Si dice offline, está roto»",
               "«Solo se configura en vivo»", "«Solo funciona con OBS»", "«Necesito clave de stream»"],
     "marks": ["?"] * 6, "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    mito(1, "TIKFINITY", "ES PAGO"),
    shot("inicio", "FALSO", "Empezás gratis", [
        (I_PRO, "Abajo del menú está «Actualizar a PRO»: es opcional.", 5.0),
        (I_PRO, "Arrancás con la versión gratis; PRO suma funciones extra.", 5.0),
    ]),
    shot("shares", "PERO OJO", "Algunas cosas son PRO", [
        (SH_MENUPRO, "En el menú de metas, fijate la etiqueta PRO al lado de cada una.", 5.5),
        (SH_TEST, "Antes de anunciar algo en tu live, probalo con «Test».", 5.0),
    ], flip=True),
    mito(2, "LO CONECTO", "ANTES DEL LIVE"),
    shot("inicio", "FALSO", "Primero el live", [
        (I_CONN_TXT, "TikFinity lo dice: «Una vez que estés en vivo, haz clic…».", 5.5),
        (I_CONN_BTN, "Arrancá el live y recién ahí tocá «Conectar a TikTok LIVE».", 5.0),
        (I_TOPBTN, "El mismo botón también está arriba, en rojo.", 4.5),
    ]),
    mito(3, "SI DICE OFFLINE", "ESTÁ ROTO"),
    shot("error", "FALSO", "Solo falta tu live", [
        (E_NOPUEDO, "Ese aviso sale porque tu directo todavía no empezó.", 5.0),
        (E_INICIA, "Iniciá la transmisión y volvé a pulsar conectar.", 5.0),
    ], flip=True),
    mito(4, "SOLO SE CONFIGURA", "ESTANDO EN VIVO"),
    shot("error", "FALSO", "Configurá con tiempo", [
        (E_CONFIG, "El mismo aviso lo aclara: podés configurar estando desconectado.", 5.5),
    ]),
    shot("config", "IDEA", "Dejalo listo antes", [
        (C_USER, "Cargá tu nombre de TikTok con tiempo, sin apuro.", 4.5),
        (C_MENU, "Puntos, OBS y demás ajustes los dejás listos antes del live.", 5.0),
    ], flip=True),
    mito(5, "SOLO FUNCIONA", "CON OBS"),
    shot("gal", "FALSO", "OBS y LIVE Studio", [
        (G_OBS, "Las superposiciones van en OBS como Fuente de Navegador.", 5.0),
        (G_LIVE, "Y en LIVE Studio: copiás la URL y la pegás.", 5.0),
        (G_DESK, "Además está la app de escritorio para Windows.", 4.5),
    ]),
    mito(6, "NECESITO CLAVE", "DE STREAM"),
    shot("gal", "FALSO", "LIVE Studio alcanza", [
        (G_LIVE, "TikFinity funciona con TikTok LIVE Studio.", 4.5),
        (G_LIVE, "Y LIVE Studio no pide clave de stream (blog de TikFinity).", 5.5),
    ], flip=True),
    {"kind": "list", "title": "Lo que SÍ es verdad", "dur": 12.0,
     "items": ["Empezás gratis", "Hay funciones PRO", "Primero el live, después conectar",
               "Offline = live sin empezar", "Se configura desconectado", "Va en OBS y en LIVE Studio"],
     "marks": ["✓"] * 6, "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "TE LEO", "lines": ["¿Qué mito", "te creías?"],
     "sub": "Contámelo en los comentarios y suscribite para más trucos.", "dur": 7.5, "fade_out": 0.8},
]
LABEL = "TikFinity · Mitos"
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
        out = f"/home/claude/build/l17_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
