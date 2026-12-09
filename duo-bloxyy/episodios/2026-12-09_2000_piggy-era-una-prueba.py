"""Duo Bloxyy · 2026-12-09 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuente: Roblox DevForum "Level Up Spotlight: MiniToon Inc" (26/8/2021, publicación oficial de Roblox): Piggy "was first
created in early 2020 in order to test NPC path-finding"; empezó como "a solo experiment" y creció hasta ser el estudio
MiniToon Inc., enfocado en historias con enseñanzas; MiniToon es canadiense y de chico diseñaba juegos de mesa con cajas
de pizza."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("PIGGY", "r"), ("ERA UNA", "w"), ("PRUEBA", "y")],
         sizes=(200, 140, 180), icon="question", dur=3.6),
    dict(type="trivia", q=["¿PARA QUÉ SE", "CREÓ PIGGY?"], options=["A) UN CONCURSO", "B) PROBAR NPC", "C) UNA CLASE"],
         answer=1, dur=7.0, source="Roblox DevForum, Level Up Spotlight 2021"),
    dict(type="hook", kicker="PRINCIPIOS DE 2020", lines=[("PROBAR CÓMO", "w"), ("SE MUEVEN", "y"), ("LOS NPC", "r")],
         sizes=(130, 150, 170), icon="ghost", dur=4.0, source="Roblox DevForum, 2021"),
    dict(type="change", name="MINITOON", label="DE UN EXPERIMENTO...", before="1 PERSONA", after="UN ESTUDIO", up=True,
         note="MiniToon Inc.", source="Roblox DevForum, 2021", dur=4.4),
    dict(type="hook", kicker="DE CHICO", lines=[("HACÍA JUEGOS", "w"), ("CON CAJAS", "y"), ("DE PIZZA", "y")],
         sizes=(130, 160, 160), icon="cube", dur=4.0, source="Roblox DevForum, 2021"),
    dict(type="outro", dur=3.0),
], title="piggy-era-una-prueba", audio="musica")
if __name__ == "__main__": main(ep)
