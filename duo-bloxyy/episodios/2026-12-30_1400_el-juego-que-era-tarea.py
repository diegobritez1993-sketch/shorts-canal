"""Duo Bloxyy · 2026-12-30 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Roblox DevForum "Creator Spotlight: BelowNatural's Journey Building Paradoxum Games": Tower Defense Simulator
empezó "in the spring of 2019" como "a development passion project for school"; al salir lo tomaron varios creadores de
contenido y pasó de ~3.000 a hasta 30.000 jugadores a la vez; equipo inicial de 6 personas, hoy ~30.
RoWatcher (30/12/2026) "Tower Defense Simulator": Paradoxum Games, lanzado junio 2019, 5.200 M de visitas (5.165.490.031),
pico registrado 104.500 a la vez (sept. 2026); ponés unidades para frenar oleadas de zombis, con amigos, jefes."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("ESTE JUEGO", "w"), ("ERA UNA", "w"), ("TAREA", "y")],
         sizes=(140, 140, 210), icon="question", dur=3.6),
    dict(type="trivia", q=["¿QUÉ JUEGO", "NACIÓ PARA LA ESCUELA?"],
         options=["A) TOWER DEFENSE SIM.", "B) BROOKHAVEN", "C) ADOPT ME!"], answer=0, dur=7.0,
         source="Roblox DevForum · Creator Spotlight"),
    dict(type="hook", kicker="PRIMAVERA DE 2019", lines=[("UN PROYECTO", "w"), ("DEL COLE", "y")],
         sizes=(140, 190), icon="star", dur=3.8, source="Roblox DevForum · Creator Spotlight"),
    dict(type="change", name="CUANDO LO VIERON LOS YOUTUBERS", label="JUGADORES A LA VEZ", before="3.000", after="30.000",
         up=True, dur=4.2, source="Roblox DevForum · Creator Spotlight"),
    dict(type="stat", value=5200, suffix=" M", label="DE VISITAS", sub="Tower Defense Simulator · Paradoxum Games",
         dur=4.0, source="RoWatcher, 30/12/2026"),
    dict(type="question", q=["¿LO JUGASTE", "CON AMIGOS?"], options=["SÍ", "NO"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-juego-que-era-tarea", audio="musica")
if __name__ == "__main__": main(ep)
