"""Duo Bloxyy · 2026-12-20 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: RoTrends (ficha 372226183, oct. 2026): Flee the Facility, creador A.W. Apps, creado el 1/7/2017,
6.100 M de visitas, género Survival / "1 vs All".
Sportskeeda "How to play Roblox Flee the Facility": los sobrevivientes buscan las computadoras del mapa y las hackean
para abrir las puertas; cuando están todas, "the Exit Doors will swing wide open"; la Bestia los atrapa con un martillo.
Flee the Facility Wiki (Fandom) "Beast": martillo → los deja en el piso, cuerda, Freeze Pod que drena la vida hasta
congelarlos."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("UNA BESTIA", "w"), ("CONTRA", "w"), ("TODOS", "r")],
         sizes=(160, 140, 220), icon="alert", dur=3.4),
    dict(type="stat", value=6100, prefix="+", suffix=" M", label="DE VISITAS", sub="Flee the Facility · A.W. Apps, 2017",
         dur=4.0, source="RoTrends, oct. 2026"),
    dict(type="list", title="SI SOS SOBREVIVIENTE", items=["HACKEÁS COMPUTADORAS", "SE ABREN LAS PUERTAS", "¡ESCAPÁS!"],
         icons=["cube", "lock", "star"], dur=4.6, source="Sportskeeda (How to play Flee the Facility)"),
    dict(type="trivia", q=["¿CON QUÉ TE", "ATRAPA LA BESTIA?"], options=["A) UNA RED", "B) UN MARTILLO", "C) UNA JAULA"],
         answer=1, dur=7.0, source="Flee the Facility Wiki (Beast)"),
    dict(type="change", name="LA CÁPSULA", label="FREEZE POD", before="ATRAPADO", after="¡CONGELADO!", up=False,
         dur=4.0, source="Flee the Facility Wiki (Beast)"),
    dict(type="outro", dur=3.0),
], title="el-juego-de-la-bestia", audio="musica")
if __name__ == "__main__": main(ep)
