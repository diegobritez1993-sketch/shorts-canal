import sys, os
from engine import Scene, render_scene

IMG = {"mc1": "1793722182059_image.png", "mc2": "1793722189452_image.png", "ultimo": "ultimo.png",
       "faq": "faq.png"}

def shot(img, badge, title, beats, dur=None, flip=False):
    bt, out = 0.9, []
    for box, text, gap in beats:
        out.append({"t": bt, "box": box, "text": text}); bt += gap
    return {"kind": "shot", "img": IMG[img], "badge": badge, "title": title, "beats": out,
            "dur": dur or round(bt + 0.8, 1), "flip": flip}

# recuadros (captura original 1024x768)
U_MC = (376, 544, 782, 652)
U_TUT = (672, 628, 754, 652)
C_MENU = (96, 416, 300, 442)
C_INTRO = (364, 220, 1016, 244)
C_ACC = (364, 246, 924, 270)
C_SERV = (364, 268, 1016, 312)
C_TUT = (384, 432, 790, 456)
C_AMBOS = (384, 478, 1016, 538)
C_MOD = (384, 558, 922, 584)
C_PLUG = (384, 590, 1016, 614)
J_TODOS = (384, 180, 1016, 226)
J_NOMBRE = (612, 247, 948, 282)
J_DOC = (384, 315, 1016, 395)
J_IP = (612, 447, 948, 483)
J_PUERTO = (612, 493, 948, 529)
J_PASS = (612, 539, 948, 575)
J_PROBAR = (612, 585, 772, 621)
Q_MC = (366, 351, 952, 375)
Q_MAS = (366, 602, 1016, 708)

S = [
    {"kind": "title", "kicker": "MINECRAFT", "lines": ["Que tu público", "controle tu Minecraft"],
     "sub": "TikFinity + Minecraft: guía completa paso a paso (2026)", "dur": 6.5, "fade_in": 0.2},
    {"kind": "list", "title": "Lo que vas a ver", "dur": 11.0,
     "items": ["Qué se puede hacer", "Dónde se configura", "¿Mod o plugin?",
               "Si jugás solo: el mod", "Si tenés servidor: el plugin", "Si no conecta: la FAQ"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.8, 1.4, 2.0, 2.6, 3.2, 3.8]},
    shot("ultimo", "PARTE 1 · LA IDEA", "Minecraft controlado por regalos", [
        (U_MC, "En Inicio → «Lo último y lo mejor» está la integración con Minecraft.", 5.0),
        (U_MC, "Tus espectadores controlan tu juego con regalos y otros eventos.", 5.0),
        (U_TUT, "«Ver tutorial»: el video oficial, por si querés verlo entero.", 4.5),
    ]),
    shot("mc1", "PARTE 2 · DÓNDE", "Conexión con Minecraft", [
        (C_MENU, "Configuración → «Conexión con Minecraft».", 4.5),
        (C_INTRO, "Sirve para invocar mobs o ejecutar comandos personalizados.", 5.0),
        (C_ACC, "Se usa con la opción «Ejecutar Comando de Minecraft» en tus Acciones.", 5.5),
        (C_TUT, "Acá también está el tutorial oficial.", 4.0),
    ], flip=True),
    shot("mc1", "PARTE 3 · ELEGÍ", "¿Mod o plugin?", [
        (C_AMBOS, "Elegí UNO: el mod o el plugin. «¡No uses ambos a la vez!»", 5.0),
        (C_MOD, "Mod de TikFinity para Fabric: solo para un jugador.", 4.5),
        (C_PLUG, "Plugin ServerTap: solo para servidor.", 4.5),
        (C_SERV, "El plugin va en servidores Bukkit, Spigot o PaperMC.", 4.5),
    ]),
    shot("mc1", "PARTE 4 · JUGÁS SOLO", "El mod de Fabric", [
        (C_MOD, "Descargalo desde este link de TikFinity, con su guía al lado.", 5.0),
        (C_MOD, "Pide Fabric API y Cloth Config. Fijate que tu versión de Minecraft coincida.", 5.5),
        (C_MOD, "Antes de probar la conexión, entrá a un mundo.", 4.5),
    ], flip=True),
    shot("mc2", "PARTE 4 · JUGÁS SOLO", "IP, puerto y prueba", [
        (J_DOC, "«La configuración predeterminada debería funcionar en la mayoría de los casos.»", 5.0),
        (J_IP, "Misma PC: dejá la IP 127.0.0.1.", 4.0),
        (J_PUERTO, "Puerto 4567: así viene, no lo cambies.", 4.0),
        (J_PROBAR, "Con el mundo abierto, tocá «Probar Conexión».", 4.5),
    ]),
    shot("mc2", "PARTE 5 · SERVIDOR", "El plugin ServerTap", [
        (J_NOMBRE, "Con ServerTap, escribí tu nombre de jugador. ¡Mayúsculas y minúsculas!", 5.5),
        (J_TODOS, "Si lo dejás vacío, los comandos van a TODOS los jugadores (@a).", 5.0),
        (J_PASS, "Contraseña: la misma «key» del config.yml de ServerTap.", 5.0),
        (J_IP, "¿El servidor está en otra PC? Poné su IP.", 4.5),
    ], flip=True),
    shot("faq", "PARTE 6 · SI FALLA", "Lo que dice la FAQ", [
        (Q_MC, "«No se pudo conectar a la IP y puerto»: tiene su respuesta en la FAQ.", 5.0),
        (Q_MC, "Servidor: que esté corriendo y con ServerTap instalado.", 4.5),
        (Q_MC, "Servidor externo: revisá la IP y abrí el puerto 4567.", 4.5),
        (Q_MAS, "Y hay más preguntas de Minecraft: conectar, varios TNT, errores del servidor.", 5.0),
    ]),
    {"kind": "list", "title": "Checklist Minecraft", "dur": 10.0,
     "items": ["Un solo método: mod o plugin", "Mundo o servidor abierto",
               "IP 127.0.0.1 y puerto 4567", "«Probar Conexión» antes del live"],
     "marks": ["✓"] * 4, "times": [0.8, 1.8, 2.8, 3.8]},
    {"kind": "list", "title": "Resumen", "dur": 11.0,
     "items": ["Configuración → Conexión con Minecraft", "Jugás solo → mod de Fabric",
               "Servidor → plugin ServerTap", "Plugin → tu nombre de jugador",
               "Acciones → Ejecutar Comando", "¿Falla? → Preguntas frecuentes"],
     "marks": ["1", "2", "3", "4", "5", "6"], "times": [0.6, 1.3, 2.0, 2.7, 3.4, 4.1]},
    {"kind": "title", "kicker": "CONTAME", "lines": ["¿Qué regalo", "pondrías?"],
     "sub": "¿Un creeper? ¿TNT? Dejalo en los comentarios y suscribite", "dur": 8.0, "fade_out": 0.8},
]
LABEL = "TikFinity · Minecraft"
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
        out = f"/home/claude/build/l13_{i:02d}.mp4"
        if os.path.exists(out): continue
        render_scene(Scene(S[i]), W, H, starts[i], total, LABEL, out)
        print("ok", i, flush=True)
