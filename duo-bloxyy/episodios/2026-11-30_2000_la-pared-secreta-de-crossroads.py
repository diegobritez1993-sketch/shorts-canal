"""Duo Bloxyy · 2026-11-30 20:00 · Secretos · VOZ IA + MÚSICA
Fuente: Roblox Wiki (Fandom) "Temple of Brickbattle/Crossroads": juego BrickBattle del grupo Temple of Brickbattle,
versión remasterizada del mapa original "Classic: Crossroads"; "classic free-for-all BrickBattle map" con bomba,
superpelota, cohete, espada, honda...; "over 4 million visits"; 2º juego más popular del grupo después de Doomspire
Brickbattle; una pared escondida con "The cake is a lie!" lleva a un teletransporte al "Spatial Rift";
el trampolín solo deja rebotar una vez cada algunos segundos."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE ROBLOX", lines=[("UNA PARED", "w"), ("ESCONDE", "w"), ("UN SECRETO", "y")],
         sizes=(140, 140, 160), icon="lock", dur=3.6,
         vo="En este mapa, una pared esconde un secreto."),
    dict(type="hook", kicker="EL MAPA", lines=[("CROSSROADS", "y"), ("UN CLÁSICO", "w"), ("REMASTERIZADO", "w")],
         sizes=(160, 130, 120), icon="cube", dur=4.2, source="Roblox Wiki (Fandom)",
         vo="Es Crósrouds, la versión remasterizada de un mapa clásico de batallas."),
    dict(type="stat", title="CROSSROADS TIENE", value=4, prefix="+", suffix=" M", label="DE VISITAS",
         sub="todos contra todos, con espadas y cohetes", dur=4.2, source="Roblox Wiki (Fandom)",
         vo="Tiene más de cuatro millones de visitas."),
    dict(type="hook", kicker="BUSCÁ LA PARED", lines=[("\"THE CAKE", "w"), ("IS A LIE!\"", "y")],
         sizes=(150, 160), icon="question", dur=4.2, source="Roblox Wiki (Fandom)",
         vo="Buscá la pared que dice: de queik is a lai."),
    dict(type="hook", kicker="TE TELETRANSPORTA", lines=[("AL", "w"), ("SPATIAL RIFT", "y")],
         sizes=(130, 160), icon="star", dur=4.0, source="Roblox Wiki (Fandom)",
         vo="Te teletransporta a un lugar escondido: el Spéishal Rift."),
    dict(type="question", q=["¿LO VAS A", "BUSCAR?"], options=["SÍ, YA", "YA LO SABÍA"], dur=4.2,
         vo="¿Lo vas a buscar? Contame en los comentarios."),
    dict(type="outro", dur=3.0),
], title="la-pared-secreta-de-crossroads", audio="musica")
if __name__ == "__main__": main(ep)
