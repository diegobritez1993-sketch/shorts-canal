"""Duo Bloxyy · 2026-11-30 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Pocket Tactics "What is Roblox Bacon?" (2024): "Bacon" = jugador nuevo; viene del pelo por defecto
"Pal Hair", que parece tiras de panceta. Beebom "Roblox Bacon" (2024/2026): el término empezó en 2014, cuando el
avatar por defecto pasó a tener ese pelo; el nombre oficial es "Pal Hair"; Roblox no lo eliminó.
Prima Games: los avatares por defecto "Bacon" reemplazaron al viejo "Noob" (piel amarilla, remera azul, pantalón verde)
en 2014; fue un cambio polémico al principio."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("¿POR QUÉ", "w"), ("TE DICEN", "w"), ("BACON?", "y")],
         sizes=(140, 140, 190), icon="question", dur=3.6),
    dict(type="trivia", q=["¿CÓMO SE LLAMA DE VERDAD", "EL PELO BACON?"], options=["A) BACON HAIR", "B) PAL HAIR", "C) NOOB HAIR"],
         answer=1, dur=7.0, source="Pocket Tactics; Beebom"),
    dict(type="hook", kicker="EL APODO", lines=[("PARECE TIRAS", "w"), ("DE PANCETA", "y")],
         sizes=(130, 170), icon="star", dur=3.8, source="Pocket Tactics"),
    dict(type="change", name="AVATAR POR DEFECTO", before="NOOB", after="BACON", label="EN 2014 CAMBIÓ", up=True,
         dur=4.4, source="Prima Games; Beebom"),
    dict(type="hook", kicker="HOY", lines=[("BACON =", "w"), ("JUGADOR NUEVO", "y")],
         sizes=(150, 130), icon="cube", dur=3.8, source="Pocket Tactics"),
    dict(type="question", q=["¿FUISTE BACON", "AL EMPEZAR?"], options=["SÍ, OBVIO", "NUNCA"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="por-que-te-dicen-bacon", audio="musica")
if __name__ == "__main__": main(ep)
