"""Duo Bloxyy · 2026-12-28 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Wikipedia "List of Roblox games" (BedWars, de Easy.gg: basado en un minijuego de Minecraft hecho por fans;
defendés tu cama e intentás destruir las de los demás; de los más jugados de Roblox en 2022).
RoWatcher (ficha de BedWars, consultada 23/12/2026): salió en mayo de 2021; 11.900 M de visitas (11.926.382.926);
+10 modos (Bed Wars, Lucky Block, SkyWars, Infected...); juntás recursos para comprar ítems y mejoras de equipo,
ganás rompiendo las camas enemigas y eliminando a los jugadores."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("EN ESTE JUEGO", "w"), ("CUIDÁS", "w"), ("TU CAMA", "y")],
         sizes=(120, 150, 210), icon="lock", dur=3.4),
    dict(type="trivia", q=["¿DE DÓNDE", "SALIÓ BEDWARS?"], options=["A) DE UNA PELI", "B) DE MINECRAFT", "C) DE UN LIBRO"],
         answer=1, dur=7.0, source="Wikipedia · List of Roblox games"),
    dict(type="hook", kicker="LA VERDAD", lines=[("UN MINIJUEGO", "w"), ("DE FANS", "y"), ("DE MINECRAFT", "w")],
         sizes=(115, 160, 115), icon="cube", dur=3.8, source="Wikipedia · List of Roblox games"),
    dict(type="stat", value=11900, suffix=" M", label="VISITAS", sub="de Easy.gg, salió en mayo de 2021", dur=4.0,
         source="RoWatcher, dic. 2026"),
    dict(type="list", title="CÓMO SE GANA", items=["JUNTÁ RECURSOS", "CUIDÁ TU CAMA", "ROMPÉ LAS OTRAS"],
         icons=["gift", "lock", "alert"], step=0.85, dur=4.4, source="RoWatcher · BedWars"),
    dict(type="question", q=["¿ROMPÉS", "O DEFENDÉS?"], options=["ROMPO CAMAS", "DEFIENDO"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="el-juego-de-cuidar-tu-cama", audio="musica")
if __name__ == "__main__": main(ep)
