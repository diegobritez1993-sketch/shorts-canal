"""Duo Bloxyy · 2026-12-11 16:00 · Secretos · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub, referencia de TextChatService (CreateDefaultCommands): crea 9 TextChatCommands por defecto
con alias principal y secundario: clear/cls, console, emote/e, help/?, mute/m, team/t, unmute/um, version/v,
whisper/w; mute y unmute se aplican a todos los canales. Cada juego puede editar o quitar estos comandos.
Roblox DevForum "List of default roblox chat commands?" (escribir /? en el chat muestra los comandos)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE ROBLOX", lines=[("COMANDOS", "w"), ("SECRETOS", "y"), ("DEL CHAT", "w")],
         sizes=(170, 180, 150), icon="chat", dur=3.2),
    dict(type="list", title="ESCRIBÍ EN EL CHAT", items=["/w NOMBRE = SUSURRO", "/t = SOLO TU EQUIPO", "/m NOMBRE = SILENCIAR"],
         icons=["chat", "star", "lock"], step=0.75, dur=4.4, source="Roblox Creator Hub (TextChatService)"),
    dict(type="trivia", q=["¿QUÉ HACE", "\"/cls\"?"], options=["A) BORRA TU CHAT", "B) TE SACA DEL JUEGO", "C) CAMBIA TU COLOR"],
         answer=0, dur=7.0, source="Roblox Creator Hub (TextChatService)"),
    dict(type="list", title="Y TAMBIÉN", items=["/um = DESILENCIAR", "/v = VERSIÓN DEL CHAT", "/? = TODOS LOS COMANDOS"],
         icons=["check", "cube", "question"], step=0.75, dur=4.4, source="Roblox Creator Hub; Roblox DevForum"),
    dict(type="alert", lines=[("OJO:", "w"), ("CADA JUEGO", "y"), ("PUEDE SACARLOS", "w")], sizes=(110, 140, 120),
         sub="SI NO ANDA, NO ES TU CULPA", source="Roblox Creator Hub", dur=3.8),
    dict(type="question", q=["¿CUÁL VAS", "A PROBAR?"], options=["/w", "/m", "/cls"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="comandos-secretos-del-chat", audio="asmr")
if __name__ == "__main__": main(ep)
