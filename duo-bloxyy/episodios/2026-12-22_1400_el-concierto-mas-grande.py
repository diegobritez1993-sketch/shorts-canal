"""Duo Bloxyy · 2026-12-22 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Guinness World Records (news, 6/2/2026) "Bruno Mars hosts largest concert in a videogame during Steal a Brainrot
on Roblox": concierto del 17/1/2026 dentro de Steal a Brainrot; 12.862.161 espectadores a la vez; récord "largest music
concert in a videogame by a single artist"; récord anterior: Travis Scott en Fortnite ("Astronomical", 24/4/2020) con
12,3 M; cantó "I Just Might" y "Locked Out of Heaven"; su personaje brainrot "Brunito Marsito" se bajó 5.428.644 veces."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("EL CONCIERTO", "w"), ("MÁS GRANDE", "y"), ("FUE EN ROBLOX", "w")],
         sizes=(140, 190, 130), icon="trophy", dur=3.6),
    dict(type="trivia", q=["¿EN QUÉ JUEGO", "CANTÓ BRUNO MARS?"], options=["A) ADOPT ME!", "B) STEAL A BRAINROT", "C) BROOKHAVEN"],
         answer=1, dur=7.0, source="Guinness World Records, 6/2/2026"),
    dict(type="stat", value=12862161, label="A LA VEZ", sub="17 de enero de 2026 · récord Guinness", dur=4.4,
         source="Guinness World Records, 2026"),
    dict(type="versus", title="¿QUIÉN TENÍA EL RÉCORD?", left=("FORTNITE 2020", "12,3"), right=("ROBLOX 2026", "12,9"), dur=4.4,
         source="Guinness World Records · en millones, a la vez"),
    dict(type="question", q=["¿A QUÉ ARTISTA", "QUERÉS VER EN ROBLOX?"], options=["UN CANTANTE", "UN YOUTUBER", "NINGUNO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-concierto-mas-grande", audio="musica")
if __name__ == "__main__": main(ep)
