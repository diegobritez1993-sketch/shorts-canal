import sys
import shorts
from shorts import hook, outro
from long16 import (shot, U_VMOD, U_VMOD_ACC, U_TEAM, U_TEAM_LINK, U_MENU, C_MIGRAR, C_IMPORT)

def lst(title, items, dur, marks=None, cols=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    if cols: d["cols"] = cols
    return d

shorts.SHORTS.update({
    "s55_voicemod": ("TikFinity · Voicemod", [
        hook("NOVEDAD", "Que tu público", "te cambie la voz", "TikFinity + Voicemod"),
        shot("ultimo", "LO ÚLTIMO", "Integración con Voicemod", [
            (U_VMOD, "Tus espectadores te cambian la voz.", 3.4),
            (U_VMOD_ACC, "Se arma en la sección Acciones.", 3.2),
            (U_VMOD, "Idea: un regalo grande y cambia tu voz.", 3.6),
        ], 11.4),
        lst("Para probar", ["Elegí un regalo", "Armala en Acciones", "Probalo antes del live"], 5.0, ["✓"] * 3),
        outro(),
    ]),
    "s56_miembros_equipo": ("TikFinity · Miembros de equipo", [
        hook("TIKTOK LIVE", "¿Tenés miembros", "de equipo?", "Dales algo extra con TikFinity"),
        shot("ultimo", "LO ÚLTIMO", "Niveles de miembros de equipo", [
            (U_TEAM, "TikTok tiene niveles para tus fans más fieles.", 3.6),
            (U_TEAM, "TikFinity te deja darles beneficios extra.", 3.4),
            (U_TEAM_LINK, "Con Texto a Voz y con Acciones y Eventos.", 3.8),
        ], 11.8),
        shot("ultimo", "DÓNDE", "Inicio · Lo último y lo mejor", [
            (U_MENU, "Lo encontrás en «Lo último y lo mejor».", 3.6),
        ], 5.2, True),
        outro(),
    ]),
    "s57_migrar": ("TikFinity · Migrar ahora", [
        hook("NUEVO TIKFINITY", "¿Te salió", "«Migrar ahora»?", "Antes de tocarlo, hacé esto"),
        shot("config", "EL AVISO", "«El nuevo TikFinity»", [
            (C_MIGRAR, "Arriba: «El nuevo TikFinity está listo».", 3.6),
            (C_MIGRAR, "«Migrar ahora» te pasa a la versión nueva.", 3.6),
        ], 8.4),
        shot("config", "ANTES", "Guardá una copia", [
            (C_IMPORT, "Configuración → «Import / Export Settings».", 3.8),
            (C_IMPORT, "Exportá tu configuración y guardala.", 3.4),
        ], 8.2, True),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
