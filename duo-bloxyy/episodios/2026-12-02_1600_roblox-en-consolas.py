"""Duo Bloxyy · 2026-12-02 16:00 · Historia de Roblox · VOZ IA + ASMR
Fuentes: Xbox Wire (26/1/2016) "ROBLOX Is Now Available For Xbox One"; Windows Central: "ROBLOX Xbox One app launches
with 15 community-built games". Escapist Magazine (2023): Roblox fue exclusivo de Xbox entre las consolas hasta el anuncio
de PlayStation. Press Start (11/10/2023): "Roblox will release on October 10th for PlayStation" (PS4 y PS5) y "after an open
beta period, Roblox is also rolling out in full to Meta Quest devices later this month".
Roblox salió en 2006 (historial) → 2023 = 17 años (cuenta propia)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("17 AÑOS", "y"), ("SIN LLEGAR A", "w"), ("PLAYSTATION", "r")],
         sizes=(180, 120, 140), icon="lock", dur=3.6,
         vo="Roblox tardó diecisiete años en llegar a PlayStation."),
    dict(type="hook", kicker="ENERO DE 2016", lines=[("SU PRIMERA", "w"), ("CONSOLA:", "w"), ("XBOX ONE", "y")],
         sizes=(130, 130, 170), icon="star", dur=4.4, source="Xbox Wire, 26/1/2016",
         vo="Su primera consola fue la Xbox One, en enero de dos mil dieciséis."),
    dict(type="stat", value=15, label="JUEGOS AL ARRANCAR", sub="todos hechos por la comunidad",
         source="Windows Central", dur=4.0,
         vo="Arrancó con solo quince juegos, hechos por jugadores."),
    dict(type="hook", kicker="OCTUBRE DE 2023", lines=[("POR FIN", "w"), ("PLAYSTATION", "y"), ("4 Y 5", "w")],
         sizes=(130, 160, 150), icon="check", dur=4.4, source="Press Start, 2023",
         vo="Recién en octubre de dos mil veintitrés llegó a PlayStation cuatro y cinco."),
    dict(type="hook", kicker="ESE MISMO MES", lines=[("LLEGÓ COMPLETO", "w"), ("A LOS LENTES VR", "y"), ("META QUEST", "w")],
         sizes=(115, 115, 140), icon="cube", dur=4.4, source="Press Start, 2023",
         vo="Y ese mismo mes llegó completo a los lentes de realidad virtual."),
    dict(type="question", q=["¿DÓNDE", "JUGÁS VOS?"], options=["CELU O COMPU", "CONSOLA"], dur=4.2,
         vo="¿Y vos, dónde jugás? Comentá."),
    dict(type="outro", dur=3.0),
], title="roblox-en-consolas", audio="asmr")
if __name__ == "__main__": main(ep)
