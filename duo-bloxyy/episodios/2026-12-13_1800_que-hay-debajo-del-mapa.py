"""Duo Bloxyy · 2026-12-13 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: Roblox Creator Docs, Workspace.FallenPartsDestroyHeight: el motor saca automáticamente las piezas que caen
por debajo de esa altura para que no caigan para siempre; el valor se puede cambiar en Studio (límites -50.000 a 50.000).
Roblox DevForum "What is the position of the bottom of the void?": por defecto es -500 (500 studs debajo del origen)
y el personaje que llega ahí muere/reaparece. 1 stud = 28 cm (Roblox Docs, ver historial #36) → 500 studs ≈ 140 m."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("¿QUÉ HAY", "w"), ("DEBAJO", "w"), ("DEL MAPA?", "r")],
         sizes=(150, 150, 170), icon="ghost", dur=3.6,
         vo="¿Qué hay debajo del mapa de Roblox?"),
    dict(type="hook", kicker="EL VACÍO", lines=[("CAÉS, CAÉS...", "w"), ("Y DE GOLPE", "w"), ("¡DESAPARECÉS!", "r")],
         sizes=(130, 130, 140), icon="question", dur=4.0,
         vo="Caés, caés, y de golpe desaparecés. ¿Por qué?"),
    dict(type="trivia", q=["¿A CUÁNTOS STUDS", "BAJO EL CENTRO?"], options=["A) 50", "B) 500", "C) NUNCA"],
         answer=1, dur=7.0, source="Roblox DevForum",
         vo="¿A cuántos studs de profundidad desaparecés? Tres, dos, uno: ¡quinientos!"),
    dict(type="stat", title="ALTURA LÍMITE", value=500, prefix="-", label="STUDS", sub="unos 140 metros hacia abajo",
         source="Roblox Creator Docs; DevForum", dur=4.2,
         vo="Por defecto es menos quinientos. Unos ciento cuarenta metros hacia abajo."),
    dict(type="hook", kicker="LA VERDAD", lines=[("ROBLOX BORRA", "w"), ("LO QUE CAE", "y"), ("Y REAPARECÉS", "w")],
         sizes=(130, 150, 130), icon="cube", dur=4.4, source="Roblox Creator Docs: FallenPartsDestroyHeight",
         vo="La verdad: no hay nada. Roblox borra lo que cae, para que no caiga para siempre."),
    dict(type="question", q=["¿TE CAÍSTE", "AL VACÍO?"], options=["SÍ, MIL VECES", "NUNCA"], dur=4.0,
         vo="¿Y vos, cuántas veces caíste al vacío? Comentá."),
    dict(type="outro", dur=3.0),
], title="que-hay-debajo-del-mapa", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
