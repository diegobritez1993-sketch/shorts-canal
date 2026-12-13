"""Duo Bloxyy · 2026-12-13 16:00 · Cosas que no sabías · SOLO TEXTO + ASMR
Fuentes: Roblox salió al público en 2006 (1/9/2006; PocketGamer, Wikipedia, ya verificado en el historial #1).
iPhone original: anunciado 9/1/2007, a la venta 29/6/2007 (MacRumors, "15 Years Ago Today, the iPhone Went On Sale").
Minecraft: primera versión pública (Classic) en 2009 (PC Gamer, "Minecraft Classic brings the original 2009 version").
Fortnite: acceso anticipado 25/7/2017, Battle Royale en septiembre de 2017 (Shacknews, "When was Fortnite made?")."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("ROBLOX ES", "w"), ("MÁS VIEJO", "y"), ("QUE ESTO", "w")],
         sizes=(140, 170, 140), icon="question", dur=3.6),
    dict(type="hook", kicker="SALIÓ EN", lines=[("2006", "y")], sizes=(320,), icon="cube", dur=3.6,
         source="Roblox salió al público el 1/9/2006"),
    dict(type="list", title="LLEGARON DESPUÉS", items=["EL IPHONE: 2007", "MINECRAFT: 2009", "FORTNITE: 2017"],
         icons=["up", "up", "up"], step=0.8, dur=5.0, source="MacRumors; PC Gamer; Shacknews"),
    dict(type="versus", title="¿QUIÉN LLEGÓ ANTES?", left=("FORTNITE", "2017"), right=("ROBLOX", "2006"),
         dur=4.2, source="Shacknews; Roblox"),
    dict(type="hook", kicker="O SEA", lines=[("11 AÑOS", "y"), ("ANTES QUE", "w"), ("FORTNITE", "w")],
         sizes=(180, 130, 140), icon="trophy", dur=4.0),
    dict(type="question", q=["¿CUÁL JUGASTE", "PRIMERO?"], options=["ROBLOX", "MINECRAFT", "FORTNITE"], dur=4.4),
    dict(type="outro", dur=3.0),
], title="roblox-es-mas-viejo", audio="asmr")
if __name__ == "__main__": main(ep)
