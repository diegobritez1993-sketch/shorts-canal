import sys, os
from engine import Scene, render_scene

IMG = {"ultimo": "ultimo.png", "config": "1793722086379_image.png",
       "canal": "canal_oficial.png", "tutos": "tutoriales_video.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
U_MENU = (100, 320, 240, 347)
U_HEAD = (366, 156, 604, 188)
U_APP = (374, 200, 784, 292)
U_APP_LINK = (578, 269, 700, 291)
U_VMOD = (374, 322, 784, 393)
U_VMOD_ACC = (430, 369, 556, 391)
U_TEAM = (374, 424, 784, 513)
U_TEAM_LINK = (460, 488, 692, 511)
C_MIGRAR = (330, 84, 694, 108)
C_DESK = (348, 190, 1016, 221)
C_IMPORT = (100, 575, 311, 605)
C_DISCORD = (78, 688, 318, 714)
O_TITLE = (360, 236, 752, 265)
O_DESC = (360, 264, 1016, 290)
O_PROF = (408, 324, 772, 420)
T_PANEL = (702, 182, 954, 552)
T_LINKS = (718, 240, 924, 312)

S = [
    {"kind": "title", "kicker": "RESUMEN 2026", "lines": ["Lo NUEVO de", "TikFinity"],
     "sub": "5 novedades para estrenar en tus lives de 2027", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Lo que vas a ver", "dur": 10.0,
     "items": ["Dónde aparecen las novedades", "La app de escritorio", "Voicemod en Acciones",
               "Miembros de equipo", "El nuevo TikFinity", "Cómo estar al día"],
     "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    shot("ultimo", "PRIMERO", "Dónde mirar", [
        (U_MENU, "En el menú Inicio tocá «Lo último y lo mejor».", 5.0),
        (U_HEAD, "Ahí TikFinity junta todo lo nuevo que fue agregando.", 5.0),
    ]),
    shot("ultimo", "NOVEDAD 1", "App de escritorio", [
        (U_APP, "TikFinity ya está como aplicación de escritorio para Windows.", 5.0),
        (U_APP, "Según TikFinity, trae mejoras de estabilidad y funciones exclusivas.", 5.5),
        (U_APP_LINK, "Se baja desde el enlace «Descárgalo aquí».", 4.5),
    ], flip=True),
    shot("config", "TAMBIÉN ACÁ", "El aviso en Configuración", [
        (C_DESK, "En Configuración te aparece el aviso «TikFinity Desktop App».", 5.0),
        (C_DESK, "Es para Windows. Si no usás Windows, seguís en el navegador.", 5.5),
    ]),
    shot("ultimo", "NOVEDAD 2", "Voicemod", [
        (U_VMOD, "Integración con Voicemod: tus espectadores te cambian la voz.", 5.0),
        (U_VMOD_ACC, "Está en la sección Acciones, como cualquier otra acción.", 4.5),
        (U_VMOD, "Idea: un regalo grande y tu voz cambia por un rato.", 4.5),
    ], flip=True),
    shot("ultimo", "NOVEDAD 3", "Miembros de equipo", [
        (U_TEAM, "TikTok tiene niveles de miembros de equipo para tus fieles.", 5.0),
        (U_TEAM, "TikFinity te deja darles beneficios extra.", 4.5),
        (U_TEAM_LINK, "Con Texto a Voz y con Acciones y Eventos.", 4.5),
    ]),
    {"kind": "list", "title": "Ideas para estrenar", "dur": 10.5, "cols": 1,
     "items": ["Regalo grande → cambio de voz", "Miembros de equipo → su mensaje en voz",
               "Miembros de equipo → una acción solo para ellos"],
     "marks": ["★"] * 3, "times": [0.8, 2.2, 3.6]},
    shot("config", "NOVEDAD 4", "El nuevo TikFinity", [
        (C_MIGRAR, "Arriba de todo: «El nuevo TikFinity está listo para tu cuenta».", 5.5),
        (C_MIGRAR, "Con «Migrar ahora» pasás tu cuenta a la versión nueva.", 5.0),
        (C_IMPORT, "Antes, guardá una copia con «Import / Export Settings».", 5.0),
    ], flip=True),
    shot("canal", "NOVEDAD 5", "Enterate primero", [
        (O_TITLE, "En Inicio está el canal oficial de TikFinity en TikTok.", 5.0),
        (O_DESC, "Actualizaciones, eventos y consejos, con tutoriales en video.", 5.0),
        (O_PROF, "Buscalo como tikfinity.official y seguilo.", 4.5),
    ]),
    shot("tutos", "Y SI TE TRABÁS", "Tutoriales y ayuda", [
        (T_PANEL, "En Inicio también hay «Tutoriales en vídeo».", 4.5),
        (T_LINKS, "Por ejemplo: cómo poner alertas y configurar el chat de voz.", 5.0),
    ], flip=True),
    shot("config", "AYUDA", "El Discord de TikFinity", [
        (C_DISCORD, "Abajo del menú: «¿Necesitar ayuda?» te lleva a su Discord.", 5.5),
    ]),
    {"kind": "list", "title": "Tu lista para 2027", "dur": 11.0,
     "items": ["Mirá «Lo último y lo mejor»", "Probá la app si usás Windows", "Armá una acción con Voicemod",
               "Premiá a tus miembros de equipo", "Copia antes de migrar", "Seguí el canal oficial"],
     "marks": ["✓"] * 6, "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "TE LEO", "lines": ["¿Qué novedad vas", "a probar primero?"],
     "sub": "Contámelo en los comentarios y suscribite. ¡Feliz 2027!", "dur": 7.5, "fade_out": 0.8},
]
LABEL = "TikFinity · Novedades 2026"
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
        out = f"/home/claude/build/l16_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
