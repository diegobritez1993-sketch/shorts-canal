import sys
import shorts
from shorts import hook, outro
from long10 import shot, B_CFG, B_SUP, B_ACC, B_SON, C_RESET, C_IMPORT, V_LINKS, I_BOT, G_HELP

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s34_menu_mapa": ("TikFinity · El menú en 20 s", [
        hook("TIKFINITY", "¿Perdido en", "el menú?", "Dónde está cada cosa"),
        shot("trans", "A LA IZQUIERDA", "Los íconos", [
            (B_CFG, "Configuración: tu usuario y conexiones.", 3.2),
            (B_SUP, "Superposiciones: lo que se ve en el live.", 3.2),
            (B_ACC, "El rayo: Acciones y Eventos (las alertas).", 3.2),
            (B_SON, "Sonidos: alertas de sonido y texto a voz.", 3.2),
        ], 14.5),
        outro(),
    ]),
    "s35_config_escondidos": ("TikFinity · Opciones escondidas", [
        hook("TIKFINITY", "2 opciones que", "casi nadie ve", "Al final de Configuración"),
        shot("config", "1", "Restablecer Puntos", [
            (C_RESET, "Pone los puntos de tu público en cero. Ojo.", 4.0),
        ], 6.5),
        shot("config", "2", "Import / Export Settings", [
            (C_IMPORT, "Para llevarte tu configuración.", 4.0),
        ], 6.5),
        lst("Están en", ["Configuración (2° ícono)", "Bajá hasta el final del menú"], 5.0, ["→", "↓"]),
        outro(),
    ]),
    "s36_ayuda": ("TikFinity · Dónde pedir ayuda", [
        hook("TIKFINITY", "¿Te trabaste?", "Acá hay ayuda", "3 lugares adentro de TikFinity"),
        shot("trans", "1 Y 2", "En el menú Inicio", [
            (I_BOT, "Tutoriales en video y Preguntas frecuentes.", 4.0),
        ], 6.5),
        shot("tuto", "TUTORIALES", "Videos oficiales", [
            (V_LINKS, "Cómo poner alertas y el chat de voz.", 4.0),
        ], 6.5),
        shot("gal", "3", "Abajo a la izquierda", [
            (G_HELP, "«Únete a…»: el Discord oficial.", 4.0),
        ], 6.5),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
