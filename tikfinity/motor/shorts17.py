import sys
import shorts
from shorts import hook, outro
from long17 import (shot, I_PRO, I_CONN_TXT, I_CONN_BTN, E_NOPUEDO, E_INICIA, E_CONFIG,
                    G_OBS, G_LIVE, SH_MENUPRO, C_USER)

def lst(title, items, dur, marks=None, cols=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    if cols: d["cols"] = cols
    return d

shorts.SHORTS.update({
    "s58_mito_pago": ("TikFinity · ¿Es pago?", [
        hook("MITO O VERDAD", "¿TikFinity", "es pago?", "Mirá antes de pagar nada"),
        shot("inicio", "MITO", "Empezás gratis", [
            (I_PRO, "«Actualizar a PRO» es opcional.", 3.4),
            (I_PRO, "Arrancás gratis; PRO suma extras.", 3.4),
        ], 8.2),
        shot("shares", "PERO OJO", "Algunas cosas son PRO", [
            (SH_MENUPRO, "Fijate la etiqueta PRO en cada meta.", 3.6),
        ], 5.6, True),
        outro(),
    ]),
    "s59_mito_conectar": ("TikFinity · ¿Cuándo conectar?", [
        hook("MITO O VERDAD", "¿Conectás antes", "del live?", "Es al revés"),
        shot("inicio", "MITO", "Primero el live", [
            (I_CONN_TXT, "«Una vez que estés en vivo, haz clic…»", 3.6),
            (I_CONN_BTN, "Recién ahí: «Conectar a TikTok LIVE».", 3.6),
        ], 8.4),
        shot("error", "SI TE SALE ESTO", "«Tu transmisión está offline»", [
            (E_INICIA, "Iniciá el live y volvé a conectar.", 3.6),
        ], 5.4, True),
        lst("El orden", ["Salí en vivo", "Después, Conectar"], 3.8, ["1", "2"]),
        outro(),
    ]),
    "s60_mito_obs": ("TikFinity · ¿Solo OBS?", [
        hook("MITO O VERDAD", "¿TikFinity solo", "va con OBS?", "También en LIVE Studio"),
        shot("gal", "MITO", "OBS y LIVE Studio", [
            (G_OBS, "En OBS: como Fuente de Navegador.", 3.6),
            (G_LIVE, "En LIVE Studio: copiás la URL y la pegás.", 4.0),
        ], 8.8),
        lst("Elegí tu programa", ["OBS", "TikTok LIVE Studio"], 4.2, ["✓"] * 2),
        outro(),
    ]),
    "s61_mito_offline_config": ("TikFinity · Configurar offline", [
        hook("MITO O VERDAD", "¿Hay que estar", "en vivo?", "Para configurar TikFinity, no"),
        shot("error", "LO DICE EL AVISO", "Configurá desconectado", [
            (E_NOPUEDO, "Este aviso sale si no estás en vivo.", 3.4),
            (E_CONFIG, "Pero aclara: podés configurar igual.", 3.6),
        ], 8.2),
        shot("config", "IDEA", "Dejalo listo antes", [
            (C_USER, "Cargá tu nombre de TikTok con tiempo.", 3.6),
        ], 5.4, True),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
