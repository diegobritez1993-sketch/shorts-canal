import sys, os
from engine import Scene, render_scene

IMG = {"likes": "likes.png", "follows": "follows.png", "subs": "subs.png",
       "puntos": "1793722117131_image.png", "gal": "galeria.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
L_META = (364, 306, 458, 374)
L_TIT = (457, 306, 559, 374)
L_CUANDO = (558, 306, 748, 374)
L_ACCION = (746, 306, 900, 374)
L_PREV = (434, 446, 864, 530)
F_META = (364, 331, 458, 398)
F_TIT = (457, 331, 556, 398)
F_PREV = (424, 468, 1016, 556)
F_COPY = (687, 404, 836, 442)
S_MENU = (96, 482, 294, 512)
S_TIT = (457, 276, 559, 319)
S_TEST = (836, 323, 943, 361)
S_COPY = (687, 323, 836, 361)
S_CUSTOM_MENU = (96, 517, 294, 623)
S_CUSTOM_TXT = (362, 628, 1016, 708)
P_NOMBRE = (384, 254, 950, 296)
P_MONEDA = (384, 322, 950, 362)
P_SHARE = (384, 371, 950, 411)
P_CHAT = (384, 421, 950, 461)
G_REGALO = (76, 352, 318, 383)
G_ULTIMOS = (76, 392, 318, 423)

S = [
    {"kind": "title", "kicker": "ESPECIAL FIN DE AÑO", "lines": ["Tu live de", "Año Nuevo"],
     "sub": "6 ideas con TikFinity para cerrar el 2026 a lo grande", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Las 6 ideas", "dur": 11.0,
     "items": ["Una meta de likes de fiesta", "Sorteo con meta de follows", "Meta de suscriptores",
               "Una moneda de temporada", "Una meta que suben los regalos", "El regalo de la noche"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.8, 1.4, 2.0, 2.6, 3.2, 3.8]},
    shot("likes", "IDEA 1 · LIKES", "Una meta de likes de fiesta", [
        (L_META, "«Meta»: un número que tu público pueda alcanzar esa noche.", 5.0),
        (L_TIT, "«Título»: el texto que ven todos. Ej.: «Brindis a los 10.000».", 5.0),
        (L_PREV, "Así se ve: tu título, el progreso y los likes que faltan.", 4.5),
        (L_CUANDO, "«Cuando se alcance»: qué hace la meta al completarse.", 4.5),
        (L_ACCION, "«Acción al alcanzar»: que dispare una de tus Acciones.", 5.0),
    ]),
    shot("follows", "IDEA 2 · SORTEO", "Sorteo de fin de año", [
        (F_META, "Meta de follows: ajustala al tamaño de tu live.", 4.5),
        (F_TIT, "En el título avisá el premio: «sorteamos 1».", 4.5),
        (F_PREV, "Todos ven cuánto falta para el sorteo.", 4.5),
        (F_COPY, "«Copy URL» y la pegás en OBS o LIVE Studio.", 4.5),
    ], flip=True),
    shot("subs", "IDEA 3 · SUSCRIPTORES", "Meta de suscriptores", [
        (S_MENU, "En Superposiciones de Metas: «Nuevos suscriptores» (PRO).", 5.0),
        (S_TIT, "Cambiá «Sub Goal» por algo tuyo: «Subs de Año Nuevo».", 5.0),
        (S_TEST, "«Test» para ver cómo queda sin estar en vivo.", 4.5),
    ]),
    shot("puntos", "IDEA 4 · TU MONEDA", "Una moneda de temporada", [
        (P_NOMBRE, "«Nombre de tu moneda»: cambiá «Points» por «Cohetes» o «Turrones».", 5.5),
        (P_MONEDA, "Puntos por moneda: los que regalan suman puntos.", 4.5),
        (P_SHARE, "Activá puntos por compartir: más shares en el live especial.", 5.0),
        (P_CHAT, "Y por minuto de chat: premiá al que se queda charlando.", 5.0),
    ], flip=True),
    shot("subs", "IDEA 5 · PRO", "Objetivos personalizados", [
        (S_CUSTOM_TXT, "«Objetivos personalizados»: se manejan con Acciones y Eventos.", 5.0),
        (S_CUSTOM_TXT, "Un regalo especial puede hacer subir (o bajar) la meta.", 5.0),
        (S_CUSTOM_MENU, "Tenés tres en el menú, todos con etiqueta PRO.", 4.5),
    ]),
    shot("gal", "IDEA 6 · REGALOS", "El regalo de la noche", [
        (G_REGALO, "«Regalo Overlays»: mostrá en pantalla los regalos más grandes.", 5.0),
        (G_ULTIMOS, "«Últimos X»: agradecé en pantalla al último que regaló o siguió.", 5.0),
    ], flip=True),
    {"kind": "list", "title": "Antes del gran live", "dur": 10.0,
     "items": ["Probá cada meta con «Test»", "Pegá cada URL en OBS o LIVE Studio",
               "Abrí el live y después tocá Conectar", "Elegí metas que se puedan lograr"],
     "marks": ["✓"] * 4, "times": [0.8, 1.8, 2.8, 3.8]},
    {"kind": "list", "title": "Resumen", "dur": 11.0,
     "items": ["Likes → título de fiesta", "Follows → sorteo", "Subs → meta propia (PRO)",
               "Puntos → moneda de temporada", "Objetivos → suben con regalos (PRO)",
               "Regalo Overlays → el regalo de la noche"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "¿Y VOS?", "lines": ["¿Qué meta", "vas a poner?"],
     "sub": "Contame en los comentarios y suscribite para más TikFinity", "dur": 8.0, "fade_out": 0.8},
]
LABEL = "TikFinity · Especial Año Nuevo"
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
        out = f"/home/claude/build/l11_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
