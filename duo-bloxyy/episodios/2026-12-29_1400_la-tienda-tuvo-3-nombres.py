"""Duo Bloxyy · 2026-12-29 14:00 · Historia · VOZ IA + MÚSICA
Fuente: Roblox Wiki (Fandom) "Avatar shop": el nombre original fue "Catalog" (la URL sigue siendo roblox.com/catalog);
se introdujo en 2007 con las remeras ("T-Shirts", hoy Classic T-Shirts; desde marzo de 2007 se podían subir y vender);
en diciembre de 2019 un empleado reveló que se probaba el nombre "Avatar Shop", que quedó oficial ese mismo mes;
en marzo de 2023 pasó a llamarse "Marketplace". Los ítems de alquiler (rental items) llegaron el 3/6/2009."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("LA TIENDA", "w"), ("TUVO 3", "y"), ("NOMBRES", "w")],
         sizes=(140, 200, 150), icon="gift", dur=3.6,
         vo="La tienda de Roblox tuvo tres nombres distintos."),
    dict(type="trivia", q=["¿CÓMO SE", "LLAMABA ANTES?"], options=["A) CATÁLOGO", "B) BAZAR", "C) MERCADITO"],
         answer=0, dur=7.0, source="Roblox Wiki (Fandom) · Avatar shop",
         vo="¿Cómo se llamaba al principio? ¿Catálogo, Bazar o Mercadito?"),
    dict(type="list", title="SUS 3 NOMBRES", items=["2007 · CATÁLOGO", "2019 · TIENDA DE AVATARES", "2023 · MARKETPLACE"],
         icons=["clock", "star", "check"], step=0.9, dur=4.8, source="Roblox Wiki (Fandom) · Avatar shop",
         vo="Catálogo, después Tienda de Avatares, y hoy Márketpleis."),
    dict(type="hook", kicker="EN 2007", lines=[("LO PRIMERO", "w"), ("QUE SE VENDIÓ:", "w"), ("REMERAS", "y")],
         sizes=(130, 110, 200), icon="star", dur=4.0, source="Roblox Wiki (Fandom) · Avatar shop",
         vo="Y lo primero que los jugadores vendieron fueron remeras."),
    dict(type="hook", kicker="EN 2009", lines=[("HASTA PODÍAS", "w"), ("ALQUILAR", "y"), ("ÍTEMS", "w")],
         sizes=(120, 190, 150), icon="clock", dur=3.8, source="Roblox Wiki (Fandom) · Avatar shop",
         vo="En dos mil nueve, hasta podías alquilar ítems."),
    dict(type="question", q=["¿CÓMO LE", "DECÍS VOS?"], options=["CATÁLOGO", "TIENDA", "MARKETPLACE"], dur=3.8,
         vo="¿Y vos cómo le decís? Comentá."),
    dict(type="outro", dur=3.0),
], title="la-tienda-tuvo-3-nombres", audio="musica")
if __name__ == "__main__": main(ep)
