import sys
import shorts
from shorts import hook, outro
from long11 import (shot, L_META, L_TIT, L_PREV, P_NOMBRE, P_SHARE, P_CHAT, S_MENU, S_TIT, S_TEST,
                    S_COPY, S_CUSTOM_MENU, S_CUSTOM_TXT)

PN = (600, 254, 950, 296)
PS = (384, 371, 640, 411)
PC = (384, 421, 640, 461)
CT = (362, 630, 760, 694)

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s37_meta_anio_nuevo": ("TikFinity · Meta de Año Nuevo", [
        hook("AÑO NUEVO", "Meta de likes", "de fiesta", "Para tu live de fin de año (TikFinity)"),
        shot("likes", "META DE LIKES", "Con título de fiesta", [
            (L_META, "«Meta»: un número que se pueda lograr.", 3.6),
            (L_TIT, "«Título»: «Brindis a los 10.000».", 3.6),
            (L_PREV, "Así la ve tu público en el live.", 3.4),
        ], 12.3),
        lst("Antes del live", ["Tocá «Test» para probarla", "«Copy URL» → OBS o LIVE Studio"], 5.0, ["✓", "✓"]),
        outro(),
    ]),
    "s38_moneda_temporada": ("TikFinity · Moneda de temporada", [
        hook("TIKFINITY", "Tus puntos", "con otro nombre", "Una moneda de temporada para tu live"),
        shot("puntos", "SISTEMA DE PUNTOS", "Nombre de tu moneda", [
            (PN, "Cambiá «Points» por «Cohetes».", 4.0),
            (PS, "Sumá puntos por compartir.", 3.5),
            (PC, "Y por minuto de chat.", 3.5),
        ], 12.7),
        lst("Dónde está", ["Configuración (2° ícono)", "Sistema de Puntos"], 4.6, ["→", "→"]),
        outro(),
    ]),
    "s39_meta_subs": ("TikFinity · Meta de suscriptores", [
        hook("SUSCRIPTORES", "Meta de subs", "de fin de año", "En TikFinity (función PRO)"),
        shot("subs", "METAS", "Nuevos suscriptores", [
            (S_MENU, "Metas → «Nuevos suscriptores» (PRO).", 3.8),
            (S_TIT, "Cambiá «Sub Goal» por tu título.", 3.6),
            (S_TEST, "«Test»: probala sin estar en vivo.", 3.6),
            (S_COPY, "«Copiar URL» y la pegás en OBS.", 3.6),
        ], 16.3),
        outro(),
    ]),
    "s40_objetivos_personalizados": ("TikFinity · Objetivos personalizados", [
        hook("TIKFINITY PRO", "Una meta que", "suben los regalos", "Objetivos personalizados"),
        shot("subs", "EN METAS", "Objetivos personalizados", [
            (S_CUSTOM_MENU, "Tenés 3 en el menú de Metas (PRO).", 3.8),
            (CT, "Se controlan con Acciones y Eventos.", 3.8),
            (CT, "Un regalo especial puede subir o bajar la meta.", 4.0),
        ], 13.3),
        lst("Idea para Año Nuevo", ["Un regalo especial suma a la meta", "Al llegar: «Acción al alcanzar»"], 5.0, ["+", "✓"]),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
