"""Duo Bloxyy · 2026-12-18 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: RoTrends (dic. 2026): RIVALS, creador Nosniy Games, creado 26/5/2024, 19.900 M de visitas, pico 964.300 jugadores
a la vez. RoWatcher News "RIVALS: How Roblox's Top Shooter Built a Nearly Million-Player Empire" (act. 12/12/2026):
lanzamiento 28/6/2024, pico 967.342, duelos 1v1 a 5v5, el primero en ganar 5 rondas, 30 mapas, 52 armas,
ranked desde nivel 50, solo vende cosas de look (skins), anti-trampas de SenseiWarrior (+1 M de intentos bloqueados)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("CASI", "w"), ("1 MILLÓN", "y"), ("A LA VEZ", "w")],
         sizes=(150, 210, 150), icon="trophy", dur=3.6, source="RoTrends; RoWatcher, dic. 2026"),
    dict(type="hook", kicker="RIVALS · 2024", lines=[("DUELOS", "w"), ("1 CONTRA 1", "y"), ("HASTA 5 CONTRA 5", "w")],
         sizes=(140, 170, 110), icon="cube", dur=4.0, source="Nosniy Games · RoWatcher"),
    dict(type="stat", value=19900, prefix="+", suffix=" M", label="DE VISITAS", sub="en dos años y medio",
         dur=4.2, source="RoTrends, dic. 2026"),
    dict(type="list", title="LO QUE NO SABÍAS", items=["GANA EL PRIMERO A 5 RONDAS", "RANKED DESDE NIVEL 50", "LAS SKINS SOLO SON DE LOOK"],
         icon="check", dur=5.0, source="RoWatcher, act. 12/12/2026"),
    dict(type="alert", lines=[("+1 MILLÓN", "y"), ("DE TRAMPAS", "w"), ("BLOQUEADAS", "r")], sizes=(150, 120, 140),
         sub="tiene su propio anti-trampas", dur=4.0, source="RoWatcher"),
    dict(type="question", q=["¿1V1 O 5V5?", "¿QUÉ JUGÁS?"], options=["1V1", "5V5"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-shooter-de-casi-un-millon", audio="musica")
if __name__ == "__main__": main(ep)
