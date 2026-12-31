"""Duo Bloxyy · 2026-12-31 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox Wiki (Fandom) "Surface": tipos de superficie Studs ("como la parte de arriba de los bloques de juguete,
pero rectangulares"), Inlet (solo conecta con stud, weld y universal), Smooth, Weld, Glue, Universal, Hinge, Motor;
"Smooth is the default surface type"; las superficies solo se ven y funcionan en piezas con material Plastic.
Roblox DevForum (anuncio oficial, kleptonaut, 19/8/2019) "Changes to Part Surfaces": con el pegado activado, todas las
caras planas que se tocan se sueldan "regardless of SurfaceType"; las SurfaceTypes pasan a ser solo visuales (salvo
Hinge y Motor); las texturas Stud, Inlet, Universal, Weld y Glue solo aparecen en piezas Plastic; los juegos viejos
mantienen sus uniones."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("LAS PIEZAS", "w"), ("TENÍAN", "w"), ("BOTONCITOS", "y")],
         sizes=(150, 150, 180), icon="cube", dur=3.8,
         vo="Antes, las piezas de Roblox tenían botoncitos."),
    dict(type="hook", kicker="SE LLAMABAN", lines=[("STUDS", "y")], sizes=(260,), icon="star", dur=3.4,
         source="Roblox Wiki (Fandom) · Surface",
         vo="Se llamaban estads, como en los bloques de juguete."),
    dict(type="list", title="Y SERVÍAN PARA PEGAR", items=["STUDS", "INLETS", "WELD Y GLUE"],
         icons=["cube", "check", "lock"], step=0.9, dur=4.6, source="Roblox Wiki (Fandom) · Surface",
         vo="Cada superficie servía para pegar piezas: estads, inlets, weld y glu."),
    dict(type="change", name="19 DE AGOSTO DE 2019", label="LAS SUPERFICIES", before="PEGABAN", after="SOLO DECORAN",
         up=False, note="ahora se pega todo lo que se toca", dur=4.6,
         source="Roblox DevForum · anuncio del 19/8/2019",
         vo="En agosto de dos mil diecinueve dejaron de pegar. Quedaron de adorno."),
    dict(type="alert", lines=[("HOY VIENEN", "w"), ("LISAS", "y")], sizes=(140, 200),
         sub="studs: solo en material Plastic", dur=4.4, source="Roblox Wiki (Fandom) · Surface",
         vo="Hoy las piezas vienen lisas, y los estads solo se ven en plástico."),
    dict(type="question", q=["¿STUDS", "O LISO?"], options=["STUDS", "LISO"], dur=3.6,
         vo="¿Y vos qué preferís, estads o liso? Comentá."),
    dict(type="outro", dur=3.0),
], title="las-piezas-tenian-botoncitos", audio="musica")
if __name__ == "__main__": main(ep)
