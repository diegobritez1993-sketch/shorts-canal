import sys
import shorts
from shorts import hook, outro
from long15 import (shot, A_PANEL, A_TTS, A_SND, A_ACC, A_HAB, A_ATAJO, Q_LIMIT, E_DIALOG, L_TEST)

def lst(title, items, dur, marks=None, cols=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    if cols: d["cols"] = cols
    return d

shorts.SHORTS.update({
    "s51_interruptores": ("TikFinity · Control en vivo", [
        hook("CONTROL EN VIVO", "¿Se descontrola", "tu live?", "Los 3 interruptores de TikFinity"),
        shot("inicio", "EN INICIO", "«Acceso Rápido»", [
            (A_PANEL, "Tu tablero de control está en Inicio.", 3.4),
            (A_TTS, "Texto a voz: lee los mensajes.", 3.0),
            (A_SND, "Alertas de sonido: suenan los regalos.", 3.2),
            (A_ACC, "Acciones y Eventos: lo automático.", 3.2),
            (A_HAB, "Destildá «Habilitado» y ese se apaga.", 3.4),
        ], 17.4),
        outro(),
    ]),
    "s52_que_apago": ("TikFinity · ¿Qué apago?", [
        hook("EMERGENCIA", "¿Qué apago si", "se descontrola?", "Guardalo para tu próximo live"),
        lst("Si pasa esto...", ["Mensajes molestos → TTS", "Sonidos sin parar → Alertas", "Cosas de más → Acciones"],
            6.2, ["!"] * 3),
        shot("inicio", "DÓNDE", "Inicio · Acceso Rápido", [
            (A_HAB, "Cada uno tiene su casilla «Habilitado».", 3.6),
            (A_ATAJO, "Y abajo: «Establecer Atajo de Teclado».", 3.8),
        ], 9.2, True),
        outro(),
    ]),
    "s53_limitado": ("TikFinity · Lives limitados", [
        hook("TIKTOK LIVE", "¿Te limitan", "el live?", "Lo que dice la FAQ de TikFinity"),
        shot("faq", "LA FAQ", "Directos limitados", [
            (Q_LIMIT, "Lo único fijo son las Normas de TikTok.", 3.6),
            (Q_LIMIT, "No pidas regalos ni likes a cada rato.", 3.6),
            (Q_LIMIT, "Evitá mostrar imágenes de regalos en pantalla.", 3.8),
            (Q_LIMIT, "Ni palabras como «follow» y «like».", 3.4),
        ], 16.2, True),
        outro(),
    ]),
    "s54_plan_emergencia": ("TikFinity · Plan de emergencia", [
        hook("ANTES DEL LIVE", "Tu plan de", "emergencia", "4 cosas listas antes de empezar"),
        lst("Tené listo", ["Filtro de palabras de TikTok", "Voz solo para algunos", "Metas probadas con Test",
                           "Si se corta: live y Conectar"], 7.0, ["✓"] * 4),
        shot("error", "SI SE CORTA", "«Transmisión offline»", [
            (E_DIALOG, "Volvé a abrir el live en TikTok.", 3.4),
            (E_DIALOG, "Recién ahí tocá Conectar.", 3.0),
        ], 8.2),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
