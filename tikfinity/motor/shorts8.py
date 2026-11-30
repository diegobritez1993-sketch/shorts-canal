import sys
import shorts
from shorts import hook, outro
from long8 import shot, G_ICON, G_REGALO, G_ULTIMOS, G_NOTA, SH_COPY, SH_TEST, SH_PER

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s27_regalo_overlays": ("TikFinity · Regalos en pantalla", [
        hook("TIKFINITY", "Mostrá tu", "regalo TOP", "En pantalla, en tu live de TikTok"),
        shot("galeria", "SUPERPOSICIONES", "Regalo Overlays", [
            (G_ICON, "Entrá a Superposiciones (ícono azul).", 3.5),
            (G_REGALO, "Abrí «Regalo Overlays».", 3.5),
            (G_ULTIMOS, "Y en «Últimos X»: tu último regalador o seguidor.", 4.0),
        ], 12.5),
        lst("Regalo Overlays", ["Top Gift: el regalo más grande", "Top Streak: el combo más largo",
                                "Gift Counter: total de regalos"], 6.5, ["✓"] * 3),
        outro(),
    ]),
    "s28_overlay_obs": ("TikFinity · Overlays en OBS", [
        hook("TIKFINITY + OBS", "Pegá un overlay", "en 3 pasos", "OBS Studio o TikTok LIVE Studio"),
        shot("shares", "CADA WIDGET", "Sus botones", [
            (SH_COPY, "«Copy URL»: copiá el link del widget.", 3.5),
            (SH_TEST, "«Test»: probalo sin estar en vivo.", 3.5),
            (SH_PER, "Engranaje: cambiá colores y fuente.", 3.5),
        ], 11.5),
        lst("Dónde pegarlo", ["OBS: Fuentes, botón +, Navegador", "LIVE Studio: Fuentes → Enlace",
                              "Pegá el link y listo"], 6.5, ["1", "2", "3"]),
        outro(),
    ]),
    "s29_overlay_borroso": ("TikFinity · Overlay borroso", [
        hook("TIKFINITY", "¿Overlay borroso", "o chiquito?", "Así lo arreglás"),
        lst("Si se ve mal", ["¿Borroso? Subí la resolución de la fuente", "No lo estires para agrandarlo",
                             "¿Chiquito en LIVE Studio? Borralo", "Agregalo de nuevo con ancho y alto"],
            8.0, ["!", "✗", "!", "✓"]),
        shot("galeria", "Y SI NO SE MUEVE", "Revisá esto", [
            (G_ICON, "Primero arrancá tu live, después conectá TikFinity.", 4.0),
            (G_NOTA, "Colores y fuente: botón «Personalizar».", 3.5),
        ], 9.0),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
