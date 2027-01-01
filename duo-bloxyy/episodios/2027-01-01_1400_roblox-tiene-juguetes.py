"""Duo Bloxyy · 2027-01-01 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Kidscreen 13/1/2017 "Jazwares brings Roblox's world into the toy space": primera serie de ~40 figuras de acción
basadas en juegos y personajes populares de Roblox, a la venta en tiendas de EE. UU. desde febrero 2017; se desarman para
mezclar piezas; incluye a Builderman; cada juguete trae un código único para canjear ítems virtuales exclusivos en Roblox.
Roblox Corporate 6/12/2017: "Celebrity Collection" en Walmart con juegos de la comunidad (Top Roblox Runway Model,
Neverland Lagoon); cada juguete trae un código para un ítem virtual único."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("ROBLOX", "w"), ("TIENE JUGUETES", "y"), ("DE VERDAD", "w")],
         sizes=(150, 130, 150), icon="gift", dur=3.4),
    dict(type="stat", value=40, prefix="~", label="FIGURAS EN LA 1ª SERIE", sub="a la venta en EE. UU. desde febrero de 2017",
         dur=4.2, source="Kidscreen (13/1/2017)"),
    dict(type="list", title="CÓMO ERAN", items=["SE DESARMAN", "MEZCLÁS PIEZAS", "ESTÁ BUILDERMAN"],
         icons=["cube", "star", "check"], step=0.8, dur=4.4, source="Kidscreen (13/1/2017)"),
    dict(type="trivia", q=["¿QUÉ TRAÍA", "CADA JUGUETE?"], options=["A) ROBUX", "B) UN CÓDIGO", "C) UNA MONEDA"],
         answer=1, dur=7.0, source="Kidscreen (13/1/2017) · ítem virtual exclusivo"),
    dict(type="hook", kicker="FIN DE 2017", lines=[("JUEGOS DE", "w"), ("LA COMUNIDAD", "y"), ("EN JUGUETE", "w")],
         sizes=(140, 130, 140), icon="trophy", dur=4.0, source="Roblox Corporate (6/12/2017)"),
    dict(type="question", q=["¿TENÉS ALGÚN", "JUGUETE DE ROBLOX?"], options=["SÍ", "NO"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="roblox-tiene-juguetes", audio="musica")
if __name__ == "__main__": main(ep)
