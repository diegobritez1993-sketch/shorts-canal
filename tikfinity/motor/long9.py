import sys, os
from engine import Scene, render_scene

IMG = {"config": "1793722086379_image.png", "inicio": "1793722010486_image.png",
       "error": "1793722108699_image.png", "obs": "1793722140819_image.png", "likes": "likes.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
C_LABEL = (384, 408, 602, 436)
C_USER = (612, 403, 948, 438)
C_BTN = (612, 455, 788, 489)
C_DESK = (347, 188, 1016, 221)
I_HDR = (409, 122, 616, 160)
I_CONN = (348, 182, 1016, 362)
I_ALL = (348, 386, 1016, 580)
I_TTS = (368, 447, 560, 559)
I_SND = (580, 447, 772, 559)
I_ACC = (792, 447, 984, 559)
E_DIALOG = (307, 218, 852, 572)
O_TXT = (364, 312, 1016, 440)
O_DATA = (612, 489, 948, 618)
O_TEST = (612, 627, 772, 663)
L_META = (364, 336, 556, 374)
L_MISMATCH = (438, 494, 862, 528)
L_COPY = (688, 380, 836, 416)
L_TEST = (837, 380, 941, 416)

S = [
    {"kind": "title", "kicker": "CHECKLIST 2026", "lines": ["Antes de", "salir en vivo"],
     "sub": "6 pasos para revisar en TikFinity antes de cada live de TikTok", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "La checklist", "dur": 11.0,
     "items": ["Tu cuenta bien puesta", "Acceso Rápido habilitado", "Que se escuche el audio",
               "OBS conectado", "Metas y overlays probados", "Live primero, TikFinity después"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.8, 1.4, 2.0, 2.6, 3.2, 3.8]},
    shot("config", "PASO 1", "Tu cuenta", [
        (C_LABEL, "En Configuración, el primer campo es obligatorio.", 4.5),
        (C_USER, "Tu nombre de TikTok tal cual, sin el @.", 4.5),
        (C_BTN, "Ese botón lo tocás recién cuando ya estés en vivo.", 5.0),
        (C_DESK, "En Windows también tenés la app de escritorio.", 4.5),
    ], flip=True),
    shot("inicio", "PASO 2", "Acceso Rápido", [
        (I_ALL, "En Inicio tenés el Acceso Rápido: tres interruptores.", 5.0),
        (I_TTS, "TTS (texto a voz): tildá «Habilitado».", 4.5),
        (I_SND, "Sound Alerts: si está destildado, no suena nada.", 4.5),
        (I_ACC, "Acciones y Eventos: lo mismo, dejalo habilitado.", 4.5),
    ]),
    {"kind": "list", "title": "PASO 3 · Que se escuche", "dur": 12.0,
     "items": ["¿Las alertas se ven pero no se oyen?", "Falta capturar el audio de TikFinity",
               "OBS: Captura de audio de aplicación", "Elegí el navegador o la app de TikFinity",
               "LIVE Studio: ocultá la fuente con el ojo"],
     "marks": ["!", "!", "1", "2", "✓"], "times": [0.8, 1.8, 2.8, 3.8, 4.8]},
    shot("obs", "PASO 4", "OBS conectado", [
        (O_TXT, "Necesitás OBS 28 o más nuevo, con el Servidor WebSocket habilitado.", 5.5),
        (O_DATA, "IP 127.0.0.1, puerto 4455 y la contraseña si tiene.", 5.0),
        (O_TEST, "Tocá «Probar Conexión» antes del live, no durante.", 5.0),
    ], flip=True),
    shot("likes", "PASO 5", "Probá tus metas", [
        (L_META, "Mirá el número de la meta y el título.", 4.5),
        (L_MISMATCH, "¿Ves? Meta 15.000 y el título dice 50.000: corregilo.", 5.5),
        (L_TEST, "Con «Test» lo ves funcionar sin estar en vivo.", 4.5),
        (L_COPY, "¿Ya está en OBS? Si no, «Copy URL» y pegalo como fuente.", 5.0),
    ]),
    {"kind": "list", "title": "Ensayo general", "dur": 10.0,
     "items": ["Cada overlay tiene su botón «Test»", "TTS y alertas tienen su prueba",
               "Mirá que se vea Y que se escuche", "Recién ahí, salí en vivo"],
     "marks": ["✓", "✓", "✓", "→"], "times": [0.8, 1.8, 2.8, 3.8]},
    shot("inicio", "PASO 6", "El orden", [
        (I_CONN, "«Una vez que estés en vivo», dice TikFinity: primero el live.", 5.5),
        (I_HDR, "Con el live andando, tocá «Conectar a TikTok LIVE».", 5.0),
    ], flip=True),
    shot("error", "SI SALE ESTO", "Transmisión offline", [
        (E_DIALOG, "Este cartel aparece si tu live todavía no arrancó.", 5.0),
        (E_DIALOG, "Confirmá que tu live esté abierto y volvé a tocar Conectar.", 5.5),
    ]),
    {"kind": "list", "title": "Errores de último momento", "dur": 11.0,
     "items": ["Usuario con @ o mal escrito", "Conectar antes de estar en vivo",
               "Overlay pegado pero sin audio", "Meta con un título que no coincide"],
     "marks": ["✗", "✗", "✗", "✗"], "times": [0.8, 1.8, 2.8, 3.8]},
    {"kind": "list", "title": "Resumen: tu checklist", "dur": 12.0,
     "items": ["Usuario sin @", "Acceso Rápido habilitado", "Audio capturado",
               "OBS: Probar Conexión", "Test a metas y overlays", "Live primero, después Conectar"],
     "marks": ["✓"] * 6, "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "¿Y VOS?", "lines": ["¿Qué revisás", "antes del live?"],
     "sub": "Contame en los comentarios y suscribite para más TikFinity", "dur": 8.0, "fade_out": 0.8},
]
LABEL = "TikFinity · Checklist del live"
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
        out = f"/home/claude/build/l9_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
