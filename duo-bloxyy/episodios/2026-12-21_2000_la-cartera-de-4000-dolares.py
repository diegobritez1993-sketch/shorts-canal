"""Duo Bloxyy · 2026-12-21 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: The Fashion Law 2021: cartera virtual "Queen Bee Dionysus" de Gucci, vendida a 475 Robux (~US$ 5,50) una hora el
17 y una hora el 18 de mayo; revendida a 350.000 Robux (~US$ 4.115); la real cuesta US$ 3.400; solo digital, no se puede
usar fuera de Roblox; después su valor de reventa cayó a menos de US$ 800. PC Gamer 7/6/2021: mismos precios."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("PAGÓ MÁS", "y"), ("POR UNA CARTERA", "w"), ("QUE NO EXISTE", "r")],
         sizes=(190, 120, 140), icon="alert", dur=3.6),
    dict(type="change", name="CARTERA GUCCI VIRTUAL", label="MAYO DE 2021", before="475 ROBUX", after="350.000", up=True,
         note="Robux: el precio de reventa", dur=4.6, source="The Fashion Law; PC Gamer, 2021"),
    dict(type="stat", value=4115, prefix="US$ ", label="POR UN ÍTEM", sub="lo que valían esos 350.000 Robux", dur=4.2,
         source="PC Gamer, 7/6/2021"),
    dict(type="versus", title="¿CUÁL VALÍA MÁS?", left=("REAL (US$)", "3.400"), right=("ROBLOX (US$)", "4.115"), dur=4.4,
         source="The Fashion Law, 2021 (en dólares)"),
    dict(type="list", title="¿Y DESPUÉS?", items=["SOLO SE USA EN ROBLOX", "BAJÓ A MENOS DE $800"], icons=["lock", "down"],
         step=1.0, dur=4.2, source="The Fashion Law, 2021"),
    dict(type="question", q=["¿CUÁNTO GASTARÍAS", "EN UN ÍTEM?"], options=["NADA", "100 ROBUX", "MÁS"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="la-cartera-de-4000-dolares", audio="musica")
if __name__ == "__main__": main(ep)
