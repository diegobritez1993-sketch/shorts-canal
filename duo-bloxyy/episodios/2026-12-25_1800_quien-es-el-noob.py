"""Duo Bloxyy · 2026-12-25 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuentes: Roblox Wiki (Fandom) "Figure (2006)": las "figures" se usaron de fines de 2005 a marzo de 2007 (el 7/3/2007
las reemplazó CharacterAppearance); al registrarte elegías una de 8 figuras; "Figure3" era la figura por defecto de los
invitados (Guests) y "su aspecto hoy se conoce como la skin 'noob'"; el default de los invitados reforzó el meme.
Pocket Tactics "Roblox noob": el noob clásico = cabeza y brazos amarillos, remera azul y pantalón verde; en 2011 el
default pasó a ser el "Cap noob".
(Invitados = modo invitado, eliminado en 2017, ya contado en el historial #2; acá solo se menciona.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿QUIÉN ES", "w"), ("EL NOOB", "y"), ("AMARILLO?", "y")],
         sizes=(150, 190, 170), icon="question", dur=3.6,
         vo="¿Quién es, de verdad, el noob amarillo?"),
    dict(type="list", title="SIEMPRE IGUAL", items=["CABEZA AMARILLA", "REMERA AZUL", "PANTALÓN VERDE"],
         icons=["star", "cube", "check"], step=0.9, dur=4.2, source="Pocket Tactics",
         vo="Cabeza amarilla, remera azul, pantalón verde. Siempre igual."),
    dict(type="trivia", q=["¿DE DÓNDE", "SALIÓ?"], options=["A) DE UN HACKER", "B) DE UN JUEGO", "C) DE ROBLOX"],
         answer=2, dur=7.0, source="Roblox Wiki (Fandom) · Figure (2006)",
         vo="¿De dónde salió? ¿De un hacker, de otro juego, o de Roblox?"),
    dict(type="hook", kicker="LA VERDAD", lines=[("ERA UN CUERPO", "w"), ("DE LOS INICIOS", "y"), ("2005 - 2007", "g")],
         sizes=(130, 140, 160), icon="cube", dur=4.2, source="Roblox Wiki (Fandom) · Figure (2006)",
         vo="Era uno de los primeros cuerpos de Roblox, de cuando todo empezaba."),
    dict(type="alert", lines=[("LO USABAN", "w"), ("LOS INVITADOS", "y")], sizes=(130, 140),
         sub="nuevo = noob", dur=4.2, source="Roblox Wiki (Fandom) · Figure (2006)",
         vo="Los invitados sin cuenta se veían así. Y nuevo, pasó a ser noob."),
    dict(type="question", q=["¿TE VESTISTE", "DE NOOB?"], options=["SÍ", "NO", "TODAVÍA NO"], dur=3.8,
         vo="¿Te vestiste de noob alguna vez? Comentá."),
    dict(type="outro", dur=3.0),
], title="quien-es-el-noob", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
