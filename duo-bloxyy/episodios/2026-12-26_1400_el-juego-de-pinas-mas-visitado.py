"""Duo Bloxyy · 2026-12-26 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: RoWatcher (ficha 3808081382, dic. 2026): The Strongest Battlegrounds, de Yielding Arts, salió en agosto de 2022,
19,9 mil millones (19.9B) de visitas, pico registrado 999,7 K jugadores a la vez (mayo 2026).
RoWatcher News "The Strongest Battlegrounds: How One Punch Man Sparked Roblox's Anime Fighter Revolution": inspirado en el
universo de One Punch Man; cada personaje tiene 8 movimientos: 4 en su forma base y 4 que se desbloquean con el
Despertar (Awakening / modo Ultimate).
Sportskeeda "Roblox Innovation Awards 2024: All Results": ganador de Best Fighting Experience = The Strongest Battlegrounds."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("UN JUEGO", "w"), ("DE PIÑAS", "y"), ("CON 19.900 M", "r"), ("DE VISITAS", "w")],
         sizes=(130, 180, 140, 120), icon="trophy", dur=3.6),
    dict(type="hook", kicker="DESDE AGOSTO 2022", lines=[("THE STRONGEST", "w"), ("BATTLEGROUNDS", "y")],
         sizes=(130, 130), icon="cube", dur=4.0, source="RoWatcher · Yielding Arts, agosto 2022"),
    dict(type="trivia", q=["¿CUÁNTOS ATAQUES", "TIENE CADA", "PERSONAJE?"], options=["A) 4", "B) 8", "C) 12"],
         answer=1, dur=7.0, source="RoWatcher News · The Strongest Battlegrounds"),
    dict(type="versus", title="LOS 8 ATAQUES", left=("FORMA BASE", "4"), right=("DESPERTAR", "4"),
         dur=4.2, source="RoWatcher News · The Strongest Battlegrounds"),
    dict(type="alert", lines=[("GANÓ EL PREMIO", "w"), ("MEJOR JUEGO", "y"), ("DE PELEA", "y")], sizes=(110, 130, 150),
         sub="Roblox Innovation Awards 2024", dur=4.0, source="Sportskeeda · Innovation Awards 2024"),
    dict(type="question", q=["¿CUÁL ES TU", "PERSONAJE?"], options=["EL PRIMERO", "OTRO", "NO LO JUEGO"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="el-juego-de-pinas-mas-visitado", audio="musica")
if __name__ == "__main__": main(ep)
