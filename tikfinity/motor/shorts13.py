import sys
import shorts
from shorts import hook, outro
from long13 import (shot, U_MC, C_MENU, C_INTRO, C_ACC, C_SERV, C_AMBOS, C_MOD, C_PLUG,
                    J_IP, J_PUERTO, J_PROBAR, Q_MC, Q_MAS)

def lst(title, items, dur, marks=None):
    d = {"kind": "list", "title": title, "dur": dur, "items": items,
         "times": [0.6 + 0.8 * k for k in range(len(items))]}
    if marks: d["marks"] = marks
    return d

shorts.SHORTS.update({
    "s44_mc_servidor": ("TikFinity · Minecraft con servidor", [
        hook("TIKFINITY + MINECRAFT", "¿Tu servidor", "sirve?", "El plugin ServerTap de TikFinity"),
        shot("mc1", "PLUGIN", "ServerTap", [
            (C_SERV, "Va en servidores Bukkit, Spigot o PaperMC.", 4.0),
            (C_PLUG, "Se descarga desde TikFinity: solo para servidor.", 3.8),
            (C_AMBOS, "Con el plugin, no instales también el mod.", 3.8),
        ], 13.6),
        lst("Después", ["Tu nombre de jugador en TikFinity", "La misma «key» del config.yml"], 4.6, ["✓", "✓"]),
        outro(),
    ]),
    "s45_mc_mod": ("TikFinity · Minecraft para un jugador", [
        hook("MINECRAFT", "¿Jugás solo?", "Usá el mod", "El mod de TikFinity para Fabric"),
        shot("mc1", "MOD", "Mod para Fabric", [
            (C_MOD, "Mod de TikFinity: solo para un jugador.", 3.6),
            (C_MOD, "Pide Fabric API y Cloth Config.", 3.4),
        ], 8.6),
        shot("mc2", "CONEXIÓN", "Dentro de un mundo", [
            (J_IP, "Misma PC: IP 127.0.0.1.", 3.2),
            (J_PUERTO, "Puerto 4567, como viene.", 3.0),
            (J_PROBAR, "Y tocá «Probar Conexión».", 3.0),
        ], 10.9, True),
        outro(),
    ]),
    "s46_mc_faq": ("TikFinity · Minecraft no conecta", [
        hook("TIKFINITY", "¿Minecraft", "no conecta?", "Lo que dice la FAQ oficial"),
        shot("faq", "PREGUNTAS FRECUENTES", "Error de conexión", [
            (Q_MC, "«No se pudo conectar a la IP y puerto especificados.»", 3.8),
            (Q_MC, "Que el servidor esté corriendo, con ServerTap.", 3.8),
            (Q_MC, "¿Servidor externo? IP correcta y puerto 4567 abierto.", 4.0),
            (Q_MAS, "Más respuestas de Minecraft, acá mismo.", 3.4),
        ], 16.7),
        outro(),
    ]),
    "s47_mc_regalos": ("TikFinity · Comandos de Minecraft", [
        hook("MINECRAFT", "Regalos que", "invocan mobs", "Ejecutar Comando de Minecraft (TikFinity)"),
        shot("ultimo", "LA IDEA", "Tu público juega", [
            (U_MC, "Controlan tu Minecraft con regalos y otros eventos.", 3.8),
        ], 5.5),
        shot("mc1", "CÓMO", "Ejecutar Comando", [
            (C_INTRO, "Invocar mobs o ejecutar comandos personalizados.", 3.8),
            (C_ACC, "En tus Acciones: «Ejecutar Comando de Minecraft».", 4.0),
            (C_MENU, "Antes, conectalo en «Conexión con Minecraft».", 3.6),
        ], 13.1, True),
        outro(),
    ]),
})

if __name__ == "__main__":
    for n in sys.argv[1:]:
        shorts.render(n, list(shorts.SHORTS).index(n) + 1)
