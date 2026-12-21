import sys
import shorts
from shorts import hook, outro
from long14 import (shot, I_RAYO, I_HAB, O_QUE, O_ESC, O_FUE, O_ACC, O_WS, O_TEST, M_META, M_ACC, M_PRO)

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s48_escena_obs": ("TikFinity · Escenas automáticas", [
        hook("TIKFINITY + OBS", "Un regalo y", "cambia la escena", "Tu live reacciona solo"),
        shot("obs", "CÓMO", "«Cambiar Escena»", [
            (O_QUE, "TikFinity controla OBS: cambia escenas y fuentes.", 3.8),
            (O_ESC, "En tus Acciones elegís «Cambiar Escena».", 3.6),
            (O_WS, "En OBS, habilitá el Servidor WebSocket.", 3.6),
            (O_TEST, "Y tocá «Probar Conexión».", 2.8),
        ], 15.0),
        outro(),
    ]),
    "s49_meta_accion": ("TikFinity · Acción al alcanzar", [
        hook("METAS", "¿Llegaste a la", "meta? Festejá", "La opción que casi nadie toca"),
        shot("subs", "EL TRUCO", "«Acción al alcanzar»", [
            (M_META, "Poné el número de tu meta.", 3.2),
            (M_ACC, "Tocá «Seleccionar» y elegí una acción tuya.", 3.8),
            (M_PRO, "Ojo: las metas tienen la etiqueta PRO.", 3.4),
        ], 11.6, True),
        lst("Ideas", ["Cambiar la escena de OBS", "Que suene un festejo", "Mostrar un cartel"], 5.4, ["★"] * 3),
        outro(),
    ]),
    "s50_nochebuena": ("TikFinity · Live de Nochebuena", [
        hook("NOCHEBUENA", "Tu live con", "sorpresa", "Un regalo activa tu decoración"),
        lst("Preparalo", ["Poné en OBS un GIF o cartel navideño", "Dejalo oculto en tu escena"], 5.0),
        shot("obs", "EN TIKFINITY", "«Activar Fuente»", [
            (O_FUE, "Creá una acción con «Activar Fuente».", 3.8),
            (O_FUE, "Asignala a un regalo y aparece en tu live.", 3.8),
        ], 9.2, True),
        shot("inicio", "REVISÁ", "Que esté habilitado", [
            (I_HAB, "Acciones y Eventos: «Habilitado».", 3.4),
        ], 5.0),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
