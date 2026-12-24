"""Duo Bloxyy · 2026-12-24 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Roblox Newsroom (24/6/2025, Anupam Singh, "The Infrastructure Supporting Record-Breaking Experiences"):
"in March 2025, Dead Rails spiked to 1 million concurrent users, using all available CPU capacity".
RoWatcher (ficha 7018190066, dic. 2026): creador RCM Games, salió en enero de 2025, 6.7B visitas; descripción: brote de
un virus en 1899 ("Zombie Plague"), la cura está en México, subís a tu tren con amigos por el desierto lleno de zombis.
Sportskeeda (guía 80.000M): "The 80,000M mark is the very end of Dead Rails", pueblo de forajidos y un puente levadizo
que tenés que bajar para ganar. Gameranx (31/3/2025): mezcla western + zombis, viaje en tren, manejar el combustible."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("UN TREN", "w"), ("CASI ROMPE", "y"), ("ROBLOX", "r")],
         sizes=(150, 170, 210), icon="alert", dur=3.6),
    dict(type="hook", kicker="DEAD RAILS · 2025", lines=[("AÑO 1899:", "w"), ("PLAGA ZOMBI", "r"), ("LA CURA ESTÁ", "w"), ("EN MÉXICO", "g")],
         sizes=(120, 150, 110, 150), icon="cube", dur=4.2, source="RoWatcher · RCM Games, enero 2025"),
    dict(type="list", title="EL VIAJE", items=["SUBÍS A TU TREN", "CUIDÁS EL COMBUSTIBLE", "80.000 M HASTA EL FINAL"],
         icons=["cube", "alert", "trophy"], step=0.8, dur=4.6, source="Gameranx (2025); Sportskeeda"),
    dict(type="stat", title="EN MARZO DE 2025", value=1000000, label="JUGANDO A LA VEZ", sub="en un solo juego de Roblox",
         dur=4.2, source="Roblox Newsroom, 24/6/2025"),
    dict(type="alert", lines=[("USÓ TODA", "w"), ("LA CAPACIDAD", "y"), ("DE ROBLOX", "r")], sizes=(120, 130, 140),
         sub="todos los procesadores (CPU)", dur=4.2, source="Roblox Newsroom, 24/6/2025"),
    dict(type="question", q=["¿LLEGASTE", "AL FINAL?"], options=["SÍ, BAJÉ EL PUENTE", "NUNCA"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="el-tren-que-casi-rompe-roblox", audio="musica")
if __name__ == "__main__": main(ep)
