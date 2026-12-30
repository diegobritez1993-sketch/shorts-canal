"""Duo Bloxyy · 2026-12-30 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox Creator Hub "Instance streaming" (create.roblox.com/docs/workspace/streaming): el motor carga
("stream in") lo que está cerca de tu personaje y quita ("stream out") primero las piezas más lejanas; activado por
defecto en los lugares nuevos creados en Studio; StreamingTargetRadius por defecto 1024 studs (distancia máxima a la que
se carga), StreamingMinRadius 64 (lo más cercano nunca se quita); con PauseOutsideLoadedArea el juego se pausa si entrás
a una zona que todavía no se cargó; ayuda en dispositivos con poca memoria."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿EL MAPA", "w"), ("APARECE", "w"), ("DE A POCO?", "y")],
         sizes=(150, 150, 170), icon="question", dur=3.6),
    dict(type="alert", lines=[("¿BUG?", "w"), ("¿HACKER?", "r")], sizes=(150, 150),
         sub="edificios que aparecen de la nada", dur=3.8),
    dict(type="hook", kicker="LA VERDAD", lines=[("SE CARGA", "w"), ("LO QUE TENÉS", "w"), ("CERCA", "y")],
         sizes=(140, 130, 200), icon="check", dur=3.8, source="Roblox Creator Hub · Instance streaming"),
    dict(type="versus", title="¿SE CARGA?", left=("CERCA", "SÍ"), right=("MUY LEJOS", "NO"),
         dur=4.2, source="Roblox Creator Hub · Instance streaming"),
    dict(type="change", name="SI CORRÉS A UNA ZONA NUEVA", label="QUÉ PUEDE PASAR", before="JUGANDO", after="PAUSA",
         up=False, note="hasta que se carga esa parte", dur=4.4, source="Roblox Creator Hub · Instance streaming"),
    dict(type="list", title="¿PARA QUÉ SIRVE?", items=["CARGA MÁS RÁPIDO", "USA MENOS MEMORIA", "ANDA EN MÁS CELUS"],
         icons=["clock", "check", "star"], step=0.85, dur=4.2, source="Roblox Creator Hub · Instance streaming"),
    dict(type="outro", dur=3.0),
], title="el-mapa-aparece-de-a-poco", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
