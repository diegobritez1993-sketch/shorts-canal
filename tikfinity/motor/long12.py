import sys, os
from engine import Scene, render_scene

IMG = {"viewers": "viewers.png", "shares": "shares.png", "puntos": "1793722117131_image.png",
       "gal": "galeria.png", "canales": "canales_en_directo.png", "follows": "follows.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
V_MENU = (96, 377, 300, 400)
V_META = (364, 344, 458, 411)
V_TIT = (457, 344, 556, 411)
V_ACCION = (746, 344, 900, 413)
V_TEST = (836, 417, 943, 455)
V_PREV = (426, 483, 1016, 573)
SH_MENU = (96, 304, 300, 327)
SH_META = (364, 418, 458, 485)
SH_TIT = (457, 418, 556, 485)
SH_COPY = (687, 491, 836, 529)
P_NOMBRE = (384, 254, 950, 296)
P_SHARE = (384, 371, 660, 411)
P_CHAT = (384, 421, 660, 461)
G_SEG = (76, 266, 316, 301)
G_ULTIMOS = (76, 392, 318, 423)
G_LIVE = (346, 292, 1016, 372)
K_MENU = (100, 418, 316, 441)
K_GRID = (340, 296, 1000, 622)
K_MAS = (502, 640, 618, 676)
F_META = (364, 331, 458, 398)
F_TIT = (457, 331, 556, 398)
F_PREV = (424, 468, 1016, 556)

S = [
    {"kind": "title", "kicker": "LIVE CHICO", "lines": ["¿Pocos viewers", "en tu live?"],
     "sub": "6 trucos de TikFinity para que tu público participe (2026)", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Los 6 trucos", "dur": 11.0,
     "items": ["Una meta de espectadores", "Que compartan tu live", "Puntos al que comparte y charla",
               "Agradecé en pantalla", "Aprendé de los que la rompen", "Un sorteo chico con follows"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.8, 1.4, 2.0, 2.6, 3.2, 3.8]},
    shot("viewers", "TRUCO 1 · ESPECTADORES", "Meta de Viewer Count", [
        (V_MENU, "En Superposiciones de Metas: «Viewer Count» (con etiqueta PRO).", 5.0),
        (V_META, "Viene en 100. Con un live chico, empezá con un número que se pueda lograr.", 5.5),
        (V_TIT, "Cambiá «Viewer Goal» por algo tuyo: «¡Lleguemos a 20!».", 5.0),
        (V_PREV, "Tu público ve el progreso y se suma para llegar.", 4.5),
        (V_ACCION, "«Acción al alcanzar»: que pase algo cuando lleguen.", 4.5),
    ]),
    shot("shares", "TRUCO 2 · COMPARTIR", "Que compartan tu live", [
        (SH_MENU, "Otra meta del mismo menú: «Shares».", 4.5),
        (SH_META, "Cada vez que comparten, tu live le llega a gente nueva.", 5.0),
        (SH_TIT, "En el título poné el premio: «regalamos…» o «baile a los 50».", 5.0),
        (SH_COPY, "«Copy URL» y la pegás en OBS o LIVE Studio.", 4.5),
    ], flip=True),
    shot("puntos", "TRUCO 3 · PUNTOS", "Premiá al que comparte", [
        (P_SHARE, "«Puntos por compartir»: viene apagado. Tildalo.", 5.0),
        (P_CHAT, "«Puntos por minuto de chat»: premiá al que se queda charlando.", 5.0),
        (P_NOMBRE, "Y ponele nombre a tu moneda: que se sienta tuya.", 4.5),
    ]),
    shot("gal", "TRUCO 4 · GRACIAS", "Agradecé en pantalla", [
        (G_ULTIMOS, "«Superposiciones de Últimos X»: tu último seguidor o el último que regaló.", 5.5),
        (G_SEG, "«Número de seguidores» (PRO): tu contador, a la vista de todos.", 5.0),
        (G_LIVE, "Para LIVE Studio: copiás la URL y la pegás como fuente nueva.", 5.0),
    ], flip=True),
    shot("canales", "TRUCO 5 · APRENDÉ", "Mirá a los que la rompen", [
        (K_MENU, "En Inicio: «Canales en directo».", 4.5),
        (K_GRID, "Lives que usan TikFinity ahora mismo, con sus espectadores.", 5.0),
        (K_GRID, "Fijate qué metas y alertas usan, y copiá la idea (no el live).", 5.0),
        (K_MAS, "«Mostrar más» para ver más canales.", 4.0),
    ]),
    shot("follows", "TRUCO 6 · SORTEO", "Un sorteo chico", [
        (F_META, "Meta de follows: con 50 alcanza para arrancar.", 4.5),
        (F_TIT, "El premio en el título: «sorteamos 1».", 4.5),
        (F_PREV, "Todos ven cuánto falta: eso empuja a seguirte.", 4.5),
    ], flip=True),
    {"kind": "list", "title": "Antes de salir en vivo", "dur": 10.0,
     "items": ["Metas chicas, que se puedan lograr", "Probá cada una con «Test»",
               "Pegá las URL en OBS o LIVE Studio", "Abrí el live y después tocá Conectar"],
     "marks": ["✓"] * 4, "times": [0.8, 1.8, 2.8, 3.8]},
    {"kind": "list", "title": "Resumen", "dur": 11.0,
     "items": ["Viewer Count → meta chica", "Shares → premio en el título", "Puntos → compartir y chat",
               "Últimos X → agradecé", "Canales en directo → ideas", "Follows → sorteo chico"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "CONTAME", "lines": ["¿Cuántos viewers", "tenés hoy?"],
     "sub": "Dejalo en los comentarios y suscribite para más TikFinity", "dur": 8.0, "fade_out": 0.8},
]
LABEL = "TikFinity · Live chico"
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
        out = f"/home/claude/build/l12_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
