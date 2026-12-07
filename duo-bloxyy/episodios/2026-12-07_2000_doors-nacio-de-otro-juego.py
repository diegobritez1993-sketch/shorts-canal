"""Duo Bloxyy · 2026-12-07 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuente: Wikipedia "Doors (game)": desarrollado por los indies LSPLASH y Red; "based on another Roblox game, Rooms";
salió el 10/8/2022 con un piso, "The Hotel"; update del 29/1/2023 agregó "a revamped version of [Rooms] as a secret
level"; piso 2 "The Mines" el 30/8/2024."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("DOORS NACIÓ", "w"), ("DE OTRO", "w"), ("JUEGO", "y")],
         sizes=(150, 150, 180), icon="question", dur=3.4),
    dict(type="trivia", q=["¿DE QUÉ JUEGO", "NACIÓ DOORS?"], options=["A) PIGGY", "B) ROOMS", "C) BROOKHAVEN"],
         answer=1, dur=7.0, source="Wikipedia, Doors (game)"),
    dict(type="hook", kicker="AGOSTO 2022", lines=[("SALIÓ CON", "w"), ("1 PISO:", "w"), ("THE HOTEL", "y")],
         sizes=(140, 140, 160), icon="star", dur=3.6, source="Wikipedia · hecho por LSPLASH y Red"),
    dict(type="hook", kicker="AGOSTO 2024", lines=[("PISO 2:", "w"), ("THE MINES", "g")], sizes=(150, 170),
         icon="cube", dur=3.6, source="Wikipedia, Doors (game)"),
    dict(type="hook", kicker="SECRETO", lines=[("ROOMS ESTÁ", "w"), ("ESCONDIDO", "y"), ("ADENTRO", "w")],
         sizes=(150, 150, 150), icon="lock", dur=3.8, source="Wikipedia: nivel secreto desde enero 2023"),
    dict(type="question", q=["¿CUÁL", "PREFERÍS?"], options=["HOTEL", "MINES"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="doors-nacio-de-otro-juego", audio="musica")
if __name__ == "__main__": main(ep)
