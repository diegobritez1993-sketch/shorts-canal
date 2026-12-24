import sys, os
from engine import Scene, render_scene

IMG = {"inicio": "inicio2.png", "faq": "faq.png", "likes": "likes.png",
       "config": "1793722086379_image.png", "error": "1793722108699_image.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
A_PANEL = (348, 190, 1016, 372)
A_TTS = (368, 242, 560, 356)
A_SND = (580, 242, 772, 356)
A_ACC = (792, 242, 984, 356)
A_HAB = (376, 288, 984, 316)
A_ATAJO = (370, 326, 984, 350)
Q_TTS = (366, 435, 794, 459)
Q_LIMIT = (366, 575, 994, 599)
Q_ACC = (366, 463, 620, 487)
L_CUANDO = (558, 306, 748, 374)
L_PREV = (434, 446, 864, 530)
L_TEST = (837, 380, 941, 416)
L_PRO = (96, 264, 300, 620)
C_RESET = (100, 447, 311, 476)
C_IMPORT = (100, 575, 311, 605)
C_USER = (612, 403, 948, 438)
C_BTN = (612, 455, 788, 489)
E_DIALOG = (307, 218, 852, 572)

S = [
    {"kind": "title", "kicker": "CONTROL EN VIVO", "lines": ["¿Se te descontrola", "el live?"],
     "sub": "6 controles de TikFinity para mantener el orden", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Los 6 controles", "dur": 10.0,
     "items": ["Los 3 interruptores", "Una tecla para cada uno", "La voz, bajo control",
               "Que no te limiten", "Metas sin sorpresas", "Tu plan B"],
     "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    shot("inicio", "CONTROL 1", "Los 3 interruptores", [
        (A_PANEL, "En Inicio está «Acceso Rápido»: tu tablero de control.", 5.0),
        (A_TTS, "TTS (Texto a voz): lo que lee los mensajes en voz alta.", 4.5),
        (A_SND, "Alertas de sonido: los sonidos de tus regalos y eventos.", 4.5),
        (A_ACC, "Acciones y Eventos: todo lo automático de tu live.", 4.5),
        (A_HAB, "Cada uno tiene su casilla «Habilitado». Destildala y ese se apaga.", 5.5),
    ]),
    shot("inicio", "CONTROL 2", "Una tecla para cada uno", [
        (A_ATAJO, "Debajo de cada uno: «Establecer Atajo de Teclado».", 5.0),
        (A_ATAJO, "Así lo manejás con una tecla, sin salir de tu juego.", 4.5),
        (A_HAB, "Antes de salir en vivo, fijate que los 3 estén habilitados.", 4.5),
    ], flip=True),
    {"kind": "list", "title": "¿Qué apago si...?", "dur": 10.5, "cols": 1,
     "items": ["Leen mensajes molestos → TTS", "Los sonidos no paran → Alertas de sonido",
               "Pasan cosas de más → Acciones y Eventos"],
     "marks": ["!"] * 3, "times": [0.8, 2.2, 3.6]},
    shot("faq", "CONTROL 3", "La voz, bajo control", [
        (Q_TTS, "En Preguntas frecuentes: «¿Existe un filtro de palabras para Texto a Voz?»", 5.5),
        (Q_TTS, "TikFinity no trae filtro propio: activá el filtro de palabras de TikTok.", 5.0),
        (Q_TTS, "Dejá la voz solo para top supporters o suscriptores.", 4.5),
        (Q_TTS, "Y ponele un tiempo de espera por usuario (cooldown).", 4.5),
    ]),
    shot("faq", "CONTROL 4", "Que no te limiten", [
        (Q_LIMIT, "«¿Por qué mis directos están limitados?» también está en la FAQ.", 5.0),
        (Q_LIMIT, "Lo único fijo son las Normas de TikTok: el algoritmo cambia seguido.", 5.0),
        (Q_LIMIT, "No pidas regalos ni likes a cada rato.", 4.0),
        (Q_LIMIT, "Y evitá mostrar imágenes de regalos o palabras como «follow» y «like» en pantalla.", 6.0),
    ], flip=True),
    shot("likes", "CONTROL 5", "Metas sin sorpresas", [
        (L_CUANDO, "«Cuando se alcance»: elegís qué hace la meta al completarse.", 5.0),
        (L_CUANDO, "Dejarla igual o que suba sola: decidilo antes del live.", 4.5),
        (L_TEST, "Tocá «Test» y mirá cómo se ve, sin estar en vivo.", 4.5),
        (L_PRO, "Ojo: las Superposiciones de Metas tienen la etiqueta PRO.", 4.5),
    ]),
    shot("config", "CONTROL 6", "Tu plan B", [
        (C_IMPORT, "«Import / Export Settings»: llevate una copia de tu configuración.", 5.0),
        (C_RESET, "«Restablecer Puntos» pone los puntos en cero: tocalo solo si estás seguro.", 5.5),
    ], flip=True),
    shot("error", "SI SE CORTA", "Transmisión offline", [
        (E_DIALOG, "¿Se cortó tu live? TikFinity muestra «Tu transmisión está offline».", 5.0),
        (E_DIALOG, "Volvé a abrir el live en TikTok y recién ahí tocá Conectar.", 5.0),
    ]),
    {"kind": "list", "title": "Tu plan de emergencia", "dur": 11.0,
     "items": ["Atajo de teclado listo", "Filtro de palabras de TikTok", "Voz solo para algunos",
               "Metas probadas con Test", "Copia de tu configuración", "Si se corta: live y Conectar"],
     "marks": ["✓"] * 6, "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "TE LEO", "lines": ["¿Qué fue lo más raro", "que pasó en tu live?"],
     "sub": "Contámelo en los comentarios y suscribite", "dur": 7.5, "fade_out": 0.8},
]
LABEL = "TikFinity · Control en vivo"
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
        out = f"/home/claude/build/l15_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
