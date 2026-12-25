"""Duo Bloxyy · 2026-12-25 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: PocketGamer.biz (7/10/2025) "Roblox's Steal a Brainrot becomes first game to surpass 25m concurrent players":
pico de 25,4 M de jugadores a la vez, el juego más jugado a la vez de la historia; superó el récord de Grow a Garden
(casi 22,4 M); antes pasó 20 M (agosto) y 24,1 M (septiembre).
Wikipedia "Steal a Brainrot": creado por SpyderSammy (DoBig Studios), salió el 16/5/2025; comprás Brainrots en una cinta
que cruza el mapa, te dan plata con el tiempo y podés robar los de otros (tipo capturar la bandera); botón de escudo en
tu base; único juego de Roblox que pasó los 25 M (copia de dic. 2026)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="RÉCORD", lines=[("EL JUEGO MÁS", "w"), ("JUGADO A LA VEZ", "y"), ("DE ROBLOX", "w")],
         sizes=(130, 130, 170), icon="trophy", dur=3.6),
    dict(type="trivia", q=["¿CUÁL ES?"], options=["A) GROW A GARDEN", "B) STEAL A BRAINROT", "C) ADOPT ME!"],
         answer=1, dur=7.0, source="PocketGamer.biz, 7/10/2025"),
    dict(type="stat", title="SU PICO", value=25400000, label="JUGANDO A LA VEZ", sub="7 de octubre de 2025",
         dur=4.2, source="PocketGamer.biz, 7/10/2025"),
    dict(type="versus", title="LE GANÓ A", left=("GROW A GARDEN", "+22 M"), right=("BRAINROT", "25,4 M"),
         dur=4.2, source="PocketGamer.biz, 7/10/2025"),
    dict(type="list", title="CÓMO SE JUEGA", items=["COMPRÁS BRAINROTS", "TE DAN PLATA", "ROBÁS LOS DE OTROS"],
         icons=["star", "up", "lock"], step=0.8, dur=4.4, source="Wikipedia · Steal a Brainrot"),
    dict(type="question", q=["¿ROBÁS O", "DEFENDÉS?"], options=["ROBO", "DEFIENDO"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-record-de-steal-a-brainrot", audio="musica")
if __name__ == "__main__": main(ep)
