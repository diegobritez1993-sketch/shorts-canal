"""Duo Bloxyy · 2026-12-15 16:00 · Historia · SOLO TEXTO + ASMR
Fuentes: Bee Swarm Simulator Wiki (Fandom): "created on March 21, 2018 and was released to the public on March 23, 2018",
más de 3 meses de desarrollo antes; hecho por Onett; 100 millones de visitas el 4/6/2018.
RoWatcher (2025-2026): "solo developer Onett", su primer y único juego en Roblox, más de 4.270 millones de visitas
(otra cifra en la misma página: 4.785 M, por eso se dice "MÁS DE 4.000 MILLONES")."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ESTE JUEGO", "w"), ("LO HIZO", "w"), ("UNA PERSONA", "y")],
         sizes=(130, 130, 150), icon="trophy", dur=3.8),
    dict(type="hook", kicker="21 DE MARZO", lines=[("2018", "y")], sizes=(320,), icon="cube", dur=3.8,
         source="Bee Swarm Simulator Wiki"),
    dict(type="hook", kicker="BEE SWARM SIMULATOR", lines=[("JUNTÁS POLEN", "w"), ("CON ABEJAS", "y"), ("CREADOR: ONETT", "g")],
         sizes=(120, 150, 110), icon="star", dur=4.2, source="Bee Swarm Simulator Wiki; RoWatcher"),
    dict(type="stat", title="EN 2 MESES Y MEDIO", value=100, suffix=" M", label="DE VISITAS", sub="el 4 de junio de 2018",
         source="Bee Swarm Simulator Wiki", dur=4.4),
    dict(type="stat", title="HOY TIENE MÁS DE", value=4000, suffix=" M", label="DE VISITAS", sub="y es su único juego en Roblox",
         source="RoWatcher, 2026", dur=4.6),
    dict(type="outro", dur=3.0),
], title="el-juego-de-una-sola-persona", audio="asmr")
if __name__ == "__main__": main(ep)
