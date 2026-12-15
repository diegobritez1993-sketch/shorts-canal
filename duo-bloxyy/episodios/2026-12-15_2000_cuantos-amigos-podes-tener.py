"""Duo Bloxyy · 2026-12-15 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Roblox DevForum "Updating Friends API & Deprecating IsOnline property from GetFriendsAsync" (24/9/2024; update del
14/1/2025: "The friend limit on Roblox has been increased from 200 to 1000"; update del 30/9/2024: usuarios que podés
bloquear "from 100 to 1000"). Sportskeeda "How many friends can you have on Roblox?": hasta 1000 amigos y seguidos ilimitados."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("ROBLOX TE", "w"), ("LIMITA LOS", "w"), ("AMIGOS", "y")],
         sizes=(140, 140, 190), icon="chat", dur=3.6),
    dict(type="trivia", q=["¿CUÁNTOS", "PODÉS TENER?"], options=["A) 200", "B) 500", "C) 1.000"],
         answer=2, dur=7.0, source="Roblox DevForum, 14/1/2025"),
    dict(type="change", name="AMIGOS", label="ENERO 2025", before="200", after="1.000", up=True,
         note="5 veces más", source="Roblox DevForum, 14/1/2025", dur=4.2),
    dict(type="change", name="BLOQUEADOS", label="SEPTIEMBRE 2024", before="100", after="1.000", up=True,
         note="también podés bloquear a más gente", source="Roblox DevForum, 30/9/2024", dur=4.2),
    dict(type="hook", kicker="¿Y SEGUIR GENTE?", lines=[("SIN", "w"), ("LÍMITE", "g")], sizes=(150, 200),
         icon="star", dur=3.6, source="Sportskeeda"),
    dict(type="outro", dur=3.0),
], title="cuantos-amigos-podes-tener", audio="musica")
if __name__ == "__main__": main(ep)
