"""Duo Bloxyy · 2026-12-19 16:00 · Cosas que no sabías · SOLO TEXTO + ASMR
Fuentes: RoTrends (dic. 2026): Arsenal, creador ROLVe, creado el 18/8/2015, 6.400 M de visitas, shooter.
Sportskeeda "Beginner's guide to Roblox Arsenal": shooter en primera persona de ROLVe Community; el modo Gun Game
mejora tu arma después de cada eliminación; el Golden Knife es el arma más buscada.
SuperCheats "Roblox Arsenal - What are the game modes": "Standard mode does not end until you get a kill with the
Golden Knife in Level 32"; otros modos terminan en el nivel 16."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("¿CÓMO SE", "w"), ("GANA", "w"), ("ARSENAL?", "y")],
         sizes=(150, 170, 200), icon="question", dur=3.4),
    dict(type="stat", value=6400, prefix="+", suffix=" M", label="DE VISITAS", sub="lo creó ROLVe en 2015",
         dur=4.0, source="RoTrends, dic. 2026"),
    dict(type="list", title="CÓMO SE JUEGA", items=["ELIMINÁS", "SUBÍS DE NIVEL", "CAMBIA TU ARMA"],
         icons=["star", "up", "cube"], dur=4.4, source="Sportskeeda; SuperCheats"),
    dict(type="hook", kicker="MODO STANDARD", lines=[("SON", "w"), ("32 NIVELES", "y")],
         sizes=(150, 180), icon="trophy", dur=3.6, source="SuperCheats"),
    dict(type="trivia", q=["¿CON QUÉ ARMA", "SE GANA?"], options=["A) UNA BAZUCA", "B) EL CUCHILLO DORADO", "C) UNA SARTÉN"],
         answer=1, dur=7.0, source="SuperCheats (Golden Knife, nivel 32)"),
    dict(type="outro", dur=3.0),
], title="como-se-gana-arsenal", audio="asmr")
if __name__ == "__main__": main(ep)
