import sys
import shorts
from shorts import hook, outro
from long12 import (shot, V_MENU, V_META, V_TIT, V_PREV, V_TEST, SH_MENU, SH_META, SH_TIT, SH_COPY,
                    P_SHARE, P_CHAT, G_ULTIMOS, G_SEG, G_LIVE)

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s41_meta_viewers": ("TikFinity · Meta de espectadores", [
        hook("LIVE CHICO", "Una meta de", "espectadores", "Viewer Count en TikFinity (PRO)"),
        shot("viewers", "METAS", "Viewer Count", [
            (V_MENU, "Metas → «Viewer Count» (PRO).", 3.6),
            (V_META, "Viene en 100: bajala a algo posible.", 3.6),
            (V_TIT, "Título: «¡Lleguemos a 20!».", 3.4),
            (V_PREV, "Tu público ve cuánto falta.", 3.4),
        ], 15.8),
        lst("Antes del live", ["«Test» para probarla", "«Copy URL» → OBS o LIVE Studio"], 4.6, ["✓", "✓"]),
        outro(),
    ]),
    "s42_compartir": ("TikFinity · Que compartan tu live", [
        hook("TIKFINITY", "Que compartan", "tu live", "Meta de shares + puntos por compartir"),
        shot("shares", "META DE SHARES", "Premio en el título", [
            (SH_META, "Meta de shares: un número posible.", 3.6),
            (SH_TIT, "En el título, el premio: «regalamos…».", 3.8),
            (SH_COPY, "«Copy URL» y a tu escena.", 3.4),
        ], 12.6),
        shot("puntos", "SISTEMA DE PUNTOS", "Puntos por compartir", [
            (P_SHARE, "Viene apagado: tildalo.", 3.4),
        ], 5.2, flip=True),
        outro(),
    ]),
    "s43_ultimos_x": ("TikFinity · Últimos X", [
        hook("TIKFINITY", "Agradecé en", "pantalla", "Tu último seguidor, a la vista de todos"),
        shot("gal", "SUPERPOSICIONES", "Últimos X", [
            (G_ULTIMOS, "«Superposiciones de Últimos X»: último seguidor o regalo.", 4.2),
            (G_SEG, "«Número de seguidores» (PRO): tu contador.", 3.8),
            (G_LIVE, "Copiás la URL y la pegás en OBS o LIVE Studio.", 4.0),
        ], 13.8),
        lst("Y en el live", ["Nombralo en voz alta o en el chat", "Que vean que vos lo viste"], 4.4, ["♥", "♥"]),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
