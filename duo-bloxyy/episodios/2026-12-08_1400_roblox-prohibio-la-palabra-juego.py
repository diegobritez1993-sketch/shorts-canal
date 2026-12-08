"""Duo Bloxyy · 2026-12-08 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: PC Gamer (17/5/2021) "Roblox has eradicated any mention of being a game": los juegos pasaron a llamarse
"experiences", la pestaña Games pasó a "Discover" y se borraron términos como "player"; vocero de Roblox: "The term
'experiences' is consistent with how we've evolved our terminology to reflect our realization of the metaverse."
The Verge (Jay Peters, 13/4/2026, repost en Pipedot): Roblox vuelve a la palabra "games"; vocera Juliet Chaitin-Lefcourt:
"'Games' is clearer and better reflects what Roblox is"; "'experiences' isn't an intuitive term for many parents..."."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("ROBLOX BORRÓ", "w"), ("LA PALABRA", "w"), ("\"JUEGO\"", "r")],
         sizes=(140, 140, 200), icon="lock", dur=3.6),
    dict(type="trivia", q=["¿CÓMO LES DECÍA", "A LOS JUEGOS?"], options=["A) MUNDOS", "B) EXPERIENCIAS", "C) PARTIDAS"],
         answer=1, dur=7.0, source="PC Gamer, mayo 2021"),
    dict(type="change", name="EN ROBLOX", label="DESDE MAYO 2021", before="JUEGOS", after="EXPERIENCIAS", up=True,
         note="y chau a la palabra \"jugador\"", dur=4.2,
         source="PC Gamer, 17/5/2021"),
    dict(type="hook", kicker="¿POR QUÉ?", lines=[("POR EL", "w"), ("METAVERSO", "y")], sizes=(150, 170),
         icon="cube", dur=3.6, source="vocero de Roblox a PC Gamer, 2021"),
    dict(type="hook", kicker="ABRIL 2026", lines=[("VOLVIERON", "w"), ("LOS JUEGOS", "g")], sizes=(150, 160),
         icon="check", dur=3.8, source="The Verge, 13/4/2026: \"es más claro\""),
    dict(type="question", q=["¿JUEGO O", "EXPERIENCIA?"], options=["JUEGO", "EXPERIENCIA"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="roblox-prohibio-la-palabra-juego", audio="musica")
if __name__ == "__main__": main(ep)
