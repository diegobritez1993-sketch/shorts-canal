"""Duo Bloxyy · 2026-12-01 16:00 · Cosas que no sabías · SOLO TEXTO + ASMR
Fuentes: Pro Game Guides "Bloxburg transitioning to free to play model": "will no longer cost 25 Robux"; gratis
"from June 15, 2024"; premios para los que pagaron: "Early Bloxburger" (título), "Comfort Master S-500" (vehículo),
"Beta Trophy"; menciona la compra de Bloxburg por Embracer Group en 2022.
The Nerd Stash (17/6/2024): "used to require a small, one-time payment of 25 Robux"; pasó a free-to-play al dejar el
acceso anticipado; el vehículo es "a couch converted into a vehicle"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("BLOXBURG", "y"), ("NO ERA", "w"), ("GRATIS", "r")],
         sizes=(170, 130, 170), icon="lock", dur=3.4),
    dict(type="trivia", q=["¿CUÁNTO COSTABA", "ENTRAR?"], options=["A) 25 ROBUX", "B) 100 ROBUX", "C) 400 ROBUX"],
         answer=0, dur=7.0, source="Pro Game Guides; The Nerd Stash"),
    dict(type="change", name="WELCOME TO BLOXBURG", label="PRECIO DE ENTRADA", before="25 ROBUX", after="GRATIS", up=True,
         note="desde el 15 de junio de 2024", source="Pro Game Guides", dur=4.6),
    dict(type="list", title="PREMIO A LOS QUE PAGARON", items=["UN SILLÓN-AUTO", "UN TÍTULO:", "\"EARLY BLOXBURGER\"", "UN TROFEO BETA"],
         icons=["gift", "star", "star", "trophy"], step=0.55, dur=4.8, source="Pro Game Guides; The Nerd Stash"),
    dict(type="question", q=["¿VOS LO", "PAGASTE?"], options=["SÍ, 25 ROBUX", "ENTRÉ GRATIS"], dur=4.4),
    dict(type="outro", dur=3.0),
], title="bloxburg-no-era-gratis", audio="asmr")
if __name__ == "__main__": main(ep)
