import sys, os
from engine import Scene, render_scene

IMG = {"galeria": "galeria.png", "shares": "shares.png", "likes": "likes.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
G_ICON = (10, 330, 62, 384)
G_MENU = (76, 185, 318, 545)
G_GAL = (76, 185, 318, 218)
G_REGALO = (76, 352, 318, 383)
G_ULTIMOS = (76, 392, 318, 423)
G_GRAF = (76, 432, 318, 463)
G_DOCKS = (76, 472, 318, 503)
G_NAV = (76, 512, 318, 543)
G_OBS = (344, 292, 1016, 331)
G_LIVE = (344, 350, 1016, 375)
G_NOTA = (344, 390, 1016, 438)
SH_URL = (366, 490, 686, 530)
SH_COPY = (688, 490, 834, 530)
SH_TEST = (837, 490, 941, 530)
SH_PER = (943, 490, 1016, 530)
SH_PREV = (366, 537, 1016, 715)

S = [
    {"kind": "title", "kicker": "SUPERPOSICIONES", "lines": ["Tus regalos", "en pantalla"],
     "sub": "Overlays de TikFinity en OBS y TikTok LIVE Studio (2026)", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Hoy vas a ver", "dur": 10.0,
     "items": ["Dónde están los overlays", "Overlays de regalos", "Últimos X, gráficas y docks",
               "Copy URL, Test y Personalizar", "Pegarlos en OBS y LIVE Studio", "Si se ve borroso o chiquito"],
     "times": [0.8, 1.4, 2.0, 2.6, 3.2, 3.8]},
    shot("galeria", "PASO 1", "Dónde están", [
        (G_ICON, "En la barra de la izquierda, tocá «Superposiciones».", 5.0),
        (G_GAL, "Arriba de todo está la «Galería de Superposiciones».", 4.5),
        (G_OBS, "Sirven para OBS como Fuente de Navegador o para Live Studio como Enlace.", 5.5),
        (G_MENU, "Cada función es un widget aparte: usás solo los que necesitás.", 5.0),
    ], flip=True),
    shot("galeria", "PASO 2", "Regalo Overlays", [
        (G_REGALO, "Acá están los overlays de regalos.", 4.5),
        (G_REGALO, "Top Gift: el regalo más grande que recibiste en el live.", 5.0),
        (G_REGALO, "Top Streak: el combo de regalos más largo de un solo espectador.", 5.0),
        (G_REGALO, "Gift Counter: cuenta el total de regalos que llegan.", 4.5),
    ]),
    {"kind": "list", "title": "Contadores de regalos", "dur": 9.5,
     "items": ["Plan gratis: 1 contador", "PRO: más contadores", "PRO: overlays premium (Coin Jar)"],
     "marks": ["✓", "+", "+"], "times": [0.8, 1.8, 2.8]},
    shot("galeria", "PASO 3", "Más widgets", [
        (G_ULTIMOS, "Últimos X: tu último seguidor o el último que te regaló.", 5.0),
        (G_GRAF, "Superposiciones gráficas: marcos para la cámara y banners.", 5.0),
        (G_DOCKS, "OBS Docks: paneles para tener TikFinity dentro de OBS.", 5.0),
        (G_NAV, "Navegador de regalos: las imágenes de los regalos de TikTok.", 5.0),
    ], flip=True),
    shot("shares", "PASO 4", "Los botones de cada widget", [
        (SH_URL, "Cada widget tiene su propio link.", 4.5),
        (SH_COPY, "«Copy URL» lo copia para pegarlo en tu programa.", 4.5),
        (SH_TEST, "«Test» dispara una prueba: lo ves funcionar sin estar en vivo.", 5.0),
        (SH_PER, "Con el engranaje (Personalizar) cambiás fuente, tamaño y colores.", 5.0),
        (SH_PREV, "Ejemplo: meta de Shares. Ojo: las metas llevan la etiqueta PRO.", 5.0),
    ]),
    {"kind": "list", "title": "En OBS Studio", "dur": 10.0,
     "items": ["Copiá el link con «Copy URL»", "Fuentes → botón +", "Elegí «Navegador»", "Pegá el link y aceptá"],
     "marks": ["1", "2", "3", "4"], "times": [0.8, 1.7, 2.6, 3.5]},
    {"kind": "list", "title": "En TikTok LIVE Studio", "dur": 9.5,
     "items": ["Copiá el link con «Copy URL»", "Fuentes → «Enlace»", "Pegá la URL y listo"],
     "marks": ["1", "2", "3"], "times": [0.8, 1.8, 2.8]},
    shot("galeria", "OJO", "Antes de salir en vivo", [
        (G_LIVE, "La galería lo dice: en Live Studio, copiá la URL y pegala como fuente nueva.", 5.5),
        (G_NOTA, "Para cambiar color o fuente: botón «Personalizar» del widget.", 5.0),
        (G_ICON, "Para que se muevan: primero arrancá tu live y después conectá TikFinity.", 5.5),
    ]),
    {"kind": "list", "title": "Si algo se ve mal", "dur": 12.0,
     "items": ["¿Borroso? Subí la resolución de la fuente", "No lo agrandes estirándolo",
               "¿Chiquito en LIVE Studio? Borralo", "Volvé a agregarlo con ancho y alto", "¿Quieto? Revisá la conexión"],
     "marks": ["!", "✗", "!", "✓", "!"], "times": [0.8, 1.8, 2.8, 3.8, 4.8]},
    {"kind": "list", "title": "Resumen rápido", "dur": 11.0,
     "items": ["Superposiciones → Galería", "Regalos: Top Gift, Top Streak, contador",
               "Copy URL → pegalo como fuente", "Test antes de salir", "Live primero, TikFinity después"],
     "marks": ["✓"] * 5, "times": [0.6, 1.4, 2.2, 3.0, 3.8]},
    {"kind": "title", "kicker": "¿Y VOS?", "lines": ["¿Qué overlay", "usás en tu live?"],
     "sub": "Contame en los comentarios y suscribite para más TikFinity", "dur": 8.0, "fade_out": 0.8},
]
LABEL = "TikFinity · Superposiciones"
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
        out = f"/home/claude/build/l8_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
