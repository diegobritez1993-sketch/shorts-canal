"""Duo Bloxyy · 2026-12-14 16:00 · Historia · VOZ IA + ASMR
Fuentes: Wikipedia "Adopt Me!" (vía Wikiwand): salió el 13/7/2017, hecho por los usuarios Bethink y NewFissy (DreamCraft,
hoy Uplift Games); al principio era solo roleplay de adoptar chicos: eras un padre que adopta o un bebé adoptado
("Prior to 2018, Adopt Me! had been solely about adopting children"); las mascotas adoptables llegaron en el verano
(boreal) de 2019 y lo hicieron explotar. Medium Roblox Developer, "Developer Spotlight: DreamCraft Studio" (27/5/2019):
NewFissy programador, Bethink director creativo y modelado 3D."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ADOPT ME", "y"), ("NO TENÍA", "w"), ("MASCOTAS", "r")],
         sizes=(170, 140, 170), icon="question", dur=3.6,
         vo="¿Sabías que Adopt Mi no tenía mascotas?"),
    dict(type="hook", kicker="13 DE JULIO", lines=[("2017", "y")], sizes=(320,), icon="cube", dur=3.8,
         source="Wikipedia \"Adopt Me!\"",
         vo="Salió en julio de dos mil diecisiete, hecho por dos usuarios."),
    dict(type="list", title="LO CREARON", items=["BETHINK: DISEÑO Y 3D", "NEWFISSY: PROGRAMACIÓN"],
         icons=["star", "star"], step=0.8, dur=4.4, source="Roblox Developer (Medium), 2019",
         vo="Bezink en diseño, y Niu Fisi en la programación."),
    dict(type="versus", title="¿A QUIÉN ADOPTABAS?", left=("BEBÉS", "2017"), right=("MASCOTAS", "2019"),
         dur=4.6, source="Wikipedia \"Adopt Me!\"",
         vo="Al principio adoptabas bebés. Eras el padre, o el bebé."),
    dict(type="hook", kicker="VERANO DE 2019", lines=[("LLEGARON", "w"), ("LAS MASCOTAS", "y"), ("Y EXPLOTÓ", "g")],
         sizes=(130, 140, 160), icon="trophy", dur=4.2, source="Wikipedia \"Adopt Me!\"",
         vo="En dos mil diecinueve llegaron las mascotas, y el juego explotó."),
    dict(type="question", q=["¿BEBÉ O", "MASCOTA?"], options=["BEBÉ", "MASCOTA"], dur=4.0,
         vo="¿Y vos qué adoptás? Comentá."),
    dict(type="outro", dur=3.0),
], title="adopt-me-no-tenia-mascotas", audio="asmr")
if __name__ == "__main__": main(ep)
