"""Duo Bloxyy · 2026-12-24 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Wikipedia/Wikiwand "Pet Simulator": Pet Simulator (2018), Pet Simulator 2 (2019, "a flop", discontinuado),
Pet Simulator X (julio 2021, más de 1.000 mascotas), Pet Simulator 99 (1/12/2023). Roblox Wiki (Fandom) "Pet Simulator 99":
creado en febrero 2022, salió el 1/12/2023, secuela de Pet Simulator X, más de 2.000 mascotas. RoWatcher (17/3/2025,
"Inside BIG Games"): estudio BIG Games de Preston Parks (BuildIntoGames); serie PS (2018), PS2 (2019), PSX (julio 2021),
PS99 (1/12/2023); PS99 pasó los 400.000 jugadores a la vez cerca del lanzamiento.
(Las fechas exactas de PS1 y PS2 no coinciden entre fuentes: se dan solo los años.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("¿Y PET", "w"), ("SIMULATOR 3?", "y")], sizes=(170, 160),
         icon="question", dur=3.6,
         vo="¿Alguna vez jugaste Pet Simulator tres?"),
    dict(type="list", title="LA SAGA", items=["2018 · PET SIM 1", "2019 · PET SIM 2", "2021 · PET SIM X", "2023 · PET SIM 99"],
         icons=["star", "down", "up", "trophy"], step=0.7, dur=5.0, source="Wikipedia; RoWatcher (2025)",
         vo="Salió el uno, después el dos, que no funcionó. Y de ahí saltaron al X."),
    dict(type="hook", kicker="LA VERDAD", lines=[("NUNCA HUBO", "w"), ("UN 3", "r")], sizes=(150, 260), icon="ghost",
         dur=3.8, source="Wikipedia · Pet Simulator",
         vo="Nunca hubo un tres. Después del X vino el noventa y nueve."),
    dict(type="change", name="PET SIM 99", label="SALIÓ EL 1/12/2023", before="X: +1.000", after="99: +2.000",
         up=True, note="mascotas distintas para juntar", dur=4.4, source="Wikipedia; Roblox Wiki (Fandom)",
         vo="El X tenía más de mil mascotas. El noventa y nueve, más de dos mil."),
    dict(type="stat", title="AL SALIR, MÁS DE", value=400000, label="JUGANDO A LA VEZ", sub="lo hizo el estudio BIG Games",
         dur=4.2, source="RoWatcher, 17/3/2025",
         vo="Al salir pasó los cuatrocientos mil jugadores a la vez."),
    dict(type="question", q=["¿CUÁL", "JUGASTE?"], options=["PET SIM X", "PET SIM 99", "NINGUNO"], dur=3.8,
         vo="¿Cuál jugaste vos? Comentá."),
    dict(type="outro", dur=3.0),
], title="nunca-hubo-pet-simulator-3", audio="musica")
if __name__ == "__main__": main(ep)
