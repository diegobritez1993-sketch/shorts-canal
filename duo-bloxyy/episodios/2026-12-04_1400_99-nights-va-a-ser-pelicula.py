"""Duo Bloxyy · 2026-12-04 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: AV Club (13/4/2026) "Roblox's 99 Nights in the Forest movie" (según The Hollywood Reporter): 20th Century Studios
(de Disney) consiguió los derechos para hacer una película de 99 Nights in the Forest; los creadores Cameron Angland,
Matthew Hufton y Alec Kieft son productores ejecutivos; juego de terror y supervivencia de Grandma's Favourite Games (2025);
pico de 14,2 millones de jugadores a la vez (solo dos juegos de Roblox lo superaron).
PC Gamer (7/5/2026): pico de 14,2 M = 2,7 veces la población de Nueva Zelanda; estudio de Nueva Zelanda.
Roblox DevForum "Creator Spotlight: The Story Behind 99 Nights in the Forest" (31/10/2025): equipo de 5 personas (3 creadores
+ un artista + un animador), hecho "in a sprint of three months".
(El mes de salida no se da: AV Club dice marzo 2025 y el DevForum junio 2025.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("UN JUEGO", "w"), ("DE ROBLOX", "w"), ("VA AL CINE", "y")],
         sizes=(150, 150, 160), icon="star", dur=3.4),
    dict(type="hook", kicker="TERROR Y SUPERVIVENCIA", lines=[("99 NIGHTS", "y"), ("IN THE", "w"), ("FOREST", "y")],
         sizes=(170, 120, 180), icon="ghost", dur=3.8, source="AV Club, 2026"),
    dict(type="stat", value=14200000, label="JUGADORES A LA VEZ", sub="2,7 veces la población de Nueva Zelanda",
         source="PC Gamer, 2026", dur=4.2),
    dict(type="trivia", q=["¿CUÁNTOS", "LO HICIERON?"], options=["A) 5 PERSONAS", "B) 50 PERSONAS", "C) 500 PERSONAS"],
         answer=0, dur=7.0, source="Roblox DevForum, 2025 (en 3 meses)"),
    dict(type="hook", kicker="2026 · LA PELÍCULA", lines=[("LA HACE", "w"), ("20TH CENTURY", "y"), ("STUDIOS", "y")],
         sizes=(130, 130, 150), icon="trophy", dur=4.0, source="AV Club (The Hollywood Reporter), 2026"),
    dict(type="question", q=["¿LA IRÍAS", "A VER?"], options=["¡SÍ, AL ESTRENO!", "PREFIERO EL JUEGO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="99-nights-va-a-ser-pelicula", audio="musica")
if __name__ == "__main__": main(ep)
