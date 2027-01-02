"""Duo Bloxyy · 2027-01-02 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: RoTrends (experiencia 2380077519, consultado 2/1/2027): Slap Battles, creado el 16/2/2021, 3.700 M de visitas,
4,7 M de favoritos, pico de 144.500 jugadores a la vez, género acción. Playgama: publicado el 16/2/2021 por Tencelll;
los jugadores se cachetean para tirarse de plataformas flotantes. Gfinity Esports "How to get all the gloves in Slap
Battles": los guantes se desbloquean sobre todo con "slaps" (cachetadas que diste), además de secretos en el mapa,
pases y eventos; el guante "Default" se tiene desde el inicio."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SABÍAS QUE", lines=[("HAY UN JUEGO", "w"), ("DE PURAS", "w"), ("CACHETADAS", "y")],
         sizes=(140, 140, 160), icon="star", dur=3.6),
    dict(type="hook", kicker="SE LLAMA", lines=[("SLAP", "y"), ("BATTLES", "y"), ("16/2/2021", "w")],
         sizes=(200, 200, 110), icon="trophy", dur=3.8, source="RoTrends · Slap Battles"),
    dict(type="list", title="CÓMO SE JUEGA", items=["ELEGÍS UN GUANTE", "CACHETEÁS A OTROS", "¡LOS TIRÁS AL VACÍO!"],
         icons=["gift", "alert", "down"], step=0.8, dur=4.6, source="Playgama · Slap Battles"),
    dict(type="trivia", q=["¿CÓMO CONSEGUÍS", "MÁS GUANTES?"], options=["A) ESPERANDO", "B) CON CACHETADAS", "C) DURMIENDO"],
         answer=1, dur=7.0, source="Gfinity Esports · Slap Battles gloves"),
    dict(type="stat", value=3700, suffix=" M", label="DE VISITAS", sub="pico: 144.500 jugando a la vez", dur=4.2,
         source="RoTrends (2/1/2027)"),
    dict(type="question", q=["¿YA LO", "JUGASTE?"], options=["SÍ", "TODAVÍA NO"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-juego-de-cachetadas", audio="musica")
if __name__ == "__main__": main(ep)
