"""Duo Bloxyy · 2026-11-29 14:00 · Cosas que no sabías · VOZ IA + MÚSICA
Fuentes: PocketGamer.biz (27/8/2025) "Roblox's peak concurrent user count hits record 47.4m as Steal a Brainrot and
Grow a Garden compete": récord de 47,4 M de usuarios conectados a la vez en agosto 2025 (julio: 32,7 M); Steam: 41,2 M.
VIVE blog (11/9/2025), citando a RTC: 47.296.412 jugadores a la vez el 23/8/2025; Steam 41.239.880 (marzo 2025);
Grow a Garden + Steal a Brainrot ≈ 80% del tráfico en ese pico.
PocketGamer.biz (7/10/2025): Steal a Brainrot pasó los 25 M a la vez (25,4 M), récord para un solo juego."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("ROBLOX LE", "w"), ("GANÓ A", "w"), ("STEAM", "y")],
         sizes=(130, 130, 190), icon="trophy", dur=3.6, vo="Roblox le ganó a Steam. Mirá."),
    dict(type="hook", kicker="23 DE AGOSTO DE 2025", lines=[("47,3", "y"), ("MILLONES", "w"), ("A LA VEZ", "w")],
         sizes=(230, 140, 120), icon="cube", dur=4.4, source="PocketGamer.biz / RTC, 2025",
         vo="Un día de agosto, cuarenta y siete millones jugaban al mismo tiempo."),
    dict(type="versus", title="MILLONES A LA VEZ", left=("STEAM", "41,2"), right=("ROBLOX", "47,3"),
         source="PocketGamer.biz, 2025", dur=4.6,
         vo="Steam, con todos sus juegos, tenía su récord en cuarenta y uno."),
    dict(type="stat", title="DOS JUEGOS ERAN", value=80, prefix="CASI ", suffix="%", label="DEL TRÁFICO",
         sub="Grow a Garden y Steal a Brainrot", source="VIVE blog / RTC, 2025", dur=4.6,
         vo="Y casi el ochenta por ciento estaba en solo dos juegos."),
    dict(type="hook", kicker="DESPUÉS, EN OCTUBRE", lines=[("STEAL A", "w"), ("BRAINROT", "y"), ("PASÓ LOS 25 M", "g")],
         sizes=(130, 160, 120), icon="up", dur=4.2, source="PocketGamer.biz, oct. 2025",
         vo="Y en octubre, Stil a Breinrot solo pasó los veinticinco millones."),
    dict(type="question", q=["¿QUÉ JUGÁS", "VOS MÁS?"], options=["GROW A GARDEN", "STEAL A BRAINROT", "OTRO"], dur=4.4,
         vo="¿Y vos, cuál jugás más? Comentá."),
    dict(type="outro", dur=3.0),
], title="47-millones-a-la-vez", audio="musica")
if __name__ == "__main__": main(ep)
