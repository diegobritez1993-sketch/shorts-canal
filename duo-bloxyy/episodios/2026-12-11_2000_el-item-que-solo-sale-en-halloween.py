"""Duo Bloxyy · 2026-12-11 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Charlie INTEL "How much is Headless Horseman bundle in Roblox": cuesta 31.000 Robux, disponible desde 2013,
solo en temporada de Halloween (fechas por año: 2013 31/10-3/11, 2014 10/10-30/10 ... 2022 3/10-1/11, 2023 15/9-1/11).
Sportskeeda "How much is the Headless Horseman bundle on Roblox? Pricing, History": salió en el evento de Halloween 2013
por 31.000 Robux; se vende en octubre y se saca en la primera semana de noviembre.
PCGamesN "Roblox Headless Horseman": 31.000 Robux; incluye la cabeza invisible ("headless") y una calabaza en la mano;
la cabeza no se vende sola."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("EL ÍTEM QUE", "w"), ("SOLO APARECE", "y"), ("EN HALLOWEEN", "r")],
         sizes=(140, 140, 140), icon="ghost", dur=3.6),
    dict(type="hook", kicker="HEADLESS HORSEMAN", lines=[("TU AVATAR", "w"), ("SIN CABEZA", "y")], sizes=(150, 170),
         icon="question", dur=3.8, source="PCGamesN"),
    dict(type="trivia", q=["¿CUÁNTO", "CUESTA?"], options=["A) 3.100 ROBUX", "B) 31.000 ROBUX", "C) 310.000 ROBUX"],
         answer=1, dur=7.0, source="Charlie INTEL; Sportskeeda"),
    dict(type="list", title="LO RARO", items=["SALIÓ EN HALLOWEEN 2013", "VUELVE CADA HALLOWEEN", "SE VA EN NOVIEMBRE"],
         icons=["clock", "star", "lock"], step=0.7, dur=4.6, source="Charlie INTEL; Sportskeeda"),
    dict(type="alert", lines=[("¿\"HEADLESS", "w"), ("GRATIS\"?", "r")], sizes=(140, 160),
         sub="ES ESTAFA: NO EXISTE", dur=3.8),
    dict(type="question", q=["¿GASTARÍAS", "31.000 ROBUX?"], options=["SÍ", "NI LOCO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-item-que-solo-sale-en-halloween", audio="musica")
if __name__ == "__main__": main(ep)
