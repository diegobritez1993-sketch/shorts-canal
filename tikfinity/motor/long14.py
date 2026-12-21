import sys, os
from engine import Scene, render_scene

IMG = {"inicio": "inicio2.png", "obs": "1793722140819_image.png", "sbot": "1793722150579_image.png",
       "ultimo": "ultimo.png", "subs": "subs.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
I_RAYO = (10, 408, 64, 474)
I_ACC = (792, 242, 984, 356)
I_HAB = (802, 290, 906, 314)
O_MENU = (96, 352, 300, 379)
O_QUE = (364, 314, 1016, 355)
O_OPC = (364, 335, 964, 356)
O_ESC = (607, 338, 709, 353)
O_FUE = (745, 338, 844, 353)
O_ACC = (896, 336, 958, 355)
O_REQ = (364, 356, 604, 377)
O_WS = (364, 377, 1016, 419)
O_IP = (612, 489, 948, 525)
O_PORT = (612, 535, 948, 618)
O_TEST = (612, 627, 772, 663)
B_MENU = (96, 384, 300, 411)
B_QUE = (364, 341, 1016, 383)
B_WS = (364, 384, 1016, 425)
B_DATA = (612, 496, 948, 624)
B_TEST = (612, 634, 772, 670)
B_LINK = (364, 426, 832, 447)
U_VOZ = (376, 324, 782, 390)
U_TECLAS = (806, 546, 1016, 674)
M_META = (366, 250, 450, 316)
M_ACC = (748, 250, 898, 320)
M_TEST = (838, 325, 940, 361)
M_PRO = (96, 264, 300, 620)
M_OBJ = (364, 672, 1016, 709)

S = [
    {"kind": "title", "kicker": "LIVE AUTOMÁTICO", "lines": ["Que los regalos", "cambien tu escena"],
     "sub": "TikFinity + OBS + Streamer.bot: tu live reacciona solo", "dur": 6.5, "fade_in": 0.2},
    shot("inicio", "LA IDEA", "Acciones y Eventos", [
        (I_RAYO, "Todo pasa por acá: el ícono del rayo, Acciones y Eventos.", 4.5),
        (I_RAYO, "Acción = lo que pasa. Evento = lo que la dispara: un regalo, un follow...", 5.5),
        (I_HAB, "En Inicio, fijate que esté «Habilitado». Si no, nada se dispara.", 5.0),
    ]),
    {"kind": "list", "title": "4 cosas que podés automatizar", "dur": 9.0,
     "items": ["Escenas y fuentes de OBS", "Acciones de Streamer.bot", "Tu voz y tu teclado", "El festejo de una meta"],
     "times": [0.8, 1.6, 2.4, 3.2]},
    shot("obs", "1 · OBS", "Escenas que cambian solas", [
        (O_QUE, "TikFinity puede controlar OBS: cambia escenas y fuentes automáticamente.", 5.0),
        (O_ESC, "«Cambiar Escena»: pasa, por ejemplo, de tu cámara a una escena de festejo.", 5.5),
        (O_FUE, "«Activar Fuente»: muestra algo puntual, como un GIF o un cartel.", 5.0),
        (O_ACC, "Las dos opciones están dentro de tus Acciones.", 4.0),
    ], flip=True),
    shot("obs", "1 · OBS", "La conexión, una sola vez", [
        (O_MENU, "Configuración → «Conexión con OBS». Requiere OBS 28 o superior.", 5.0),
        (O_WS, "En OBS: Herramientas → Configuración del Servidor WebSocket → habilitalo.", 5.5),
        (O_IP, "¿OBS en la misma PC? La IP es siempre 127.0.0.1.", 4.5),
        (O_PORT, "Puerto y contraseña: copialos de «Mostrar Información de Conexión».", 5.0),
        (O_TEST, "Y «Probar Conexión».", 3.5),
    ]),
    {"kind": "list", "title": "Armá tu primera automatización", "dur": 10.5, "cols": 1,
     "items": ["Creá en OBS la escena de festejo", "En TikFinity, creá una acción con «Cambiar Escena»",
               "Asignale un evento: por ejemplo, un regalo", "Probala antes de salir en vivo"],
     "times": [0.8, 2.2, 3.6, 5.0]},
    shot("sbot", "2 · STREAMER.BOT", "Para ir más lejos", [
        (B_QUE, "¿Ya usás Streamer.bot? TikFinity puede activar tus Acciones de ahí.", 5.0),
        (B_WS, "Antes, activá el Servidor WebSocket en la pestaña «Servidores/Clientes».", 5.0),
        (B_DATA, "Los datos que ya vienen suelen funcionar: 127.0.0.1, 8080 y «/».", 5.0),
        (B_TEST, "Tocá «Probar Conexión».", 3.5),
    ], flip=True),
    shot("sbot", "2 · STREAMER.BOT", "Cómo se dispara", [
        (B_LINK, "Está en las «Instrucciones de Configuración» oficiales.", 4.5),
        (B_LINK, "En Acciones y Eventos creás una acción del tipo Streamer.bot y elegís cuál activar.", 5.5),
        (B_LINK, "También recibe datos del live: el usuario, el regalo y las monedas.", 5.0),
    ]),
    shot("ultimo", "3 · VOZ Y TECLADO", "Que el público juegue", [
        (U_VOZ, "Voicemod: tus espectadores te cambian la voz. Está en la sección Acciones.", 5.5),
        (U_TECLAS, "Simulación de teclas: un regalo aprieta una tecla en tu Windows.", 5.0),
        (U_TECLAS, "Sirve para juegos y para programas con atajos de teclado.", 4.5),
    ], flip=True),
    shot("subs", "4 · METAS", "Un festejo automático", [
        (M_META, "Las metas también disparan cosas. Poné el número a alcanzar.", 4.5),
        (M_ACC, "En «Acción al alcanzar» tocá «Seleccionar» y elegí tu acción.", 5.0),
        (M_ACC, "Idea: que al llegar cambie la escena de OBS.", 4.0),
        (M_PRO, "Ojo: las Superposiciones de Metas tienen la etiqueta PRO.", 4.5),
    ]),
    {"kind": "list", "title": "Ideas para copiar", "dur": 11.5,
     "items": ["Regalo grande → escena de festejo", "Follow → cartel de bienvenida",
               "Meta cumplida → cambia la escena", "Regalo especial → te cambia la voz"],
     "marks": ["★"] * 4, "times": [0.8, 2.2, 3.6, 5.0]},
    {"kind": "list", "title": "Antes de salir en vivo", "dur": 10.0,
     "items": ["Acciones y Eventos habilitado", "OBS abierto y conectado", "Pocas acciones, bien probadas",
               "Plan gratis: hasta 5 acciones"],
     "marks": ["✓"] * 4, "times": [0.6, 1.6, 2.6, 3.6]},
    {"kind": "title", "kicker": "TE LEO", "lines": ["¿Qué harías que pase", "con un regalo?"],
     "sub": "Contame tu idea en los comentarios y suscribite", "dur": 7.5, "fade_out": 0.8},
]
LABEL = "TikFinity · Live automático"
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
        out = f"/home/claude/build/l14_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
