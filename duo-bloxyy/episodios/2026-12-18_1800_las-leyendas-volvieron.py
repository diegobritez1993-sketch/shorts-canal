"""Duo Bloxyy · 2026-12-18 18:00 · Misterios y leyendas · SOLO TEXTO + MISTERIO
Fuentes: Destructoid "Roblox Forsaken all killers" (11/4/2025): villanos Jason, c00lkidd, John Doe y 1x1x1x1.
RoTrends (dic. 2026): Forsaken, Forsaken Dev Team, creado 28/7/2024, 6.100 M de visitas, pico 1,2 M; género
supervivencia "1 vs All". RoWatcher: 6.062 M de visitas, pico 1,1 M (julio 2025).
La verdad de las leyendas: John Doe y 1x1x1x1 eran cuentas de prueba (historial #3 y #7: Roblox Wiki, PocketGamer, Dot Esports)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="LEYENDAS DE ROBLOX", lines=[("LAS LEYENDAS", "w"), ("VOLVIERON", "r")],
         sizes=(150, 190), icon="ghost", dur=3.6),
    dict(type="hook", kicker="FORSAKEN · 2024", lines=[("UNO", "w"), ("CONTRA", "w"), ("TODOS", "y")],
         sizes=(170, 140, 200), icon="cube", dur=4.0, source="RoTrends, dic. 2026"),
    dict(type="list", title="SUS VILLANOS", items=["JOHN DOE", "1X1X1X1", "C00LKIDD"], icon="star",
         dur=4.6, source="Destructoid, 11/4/2025"),
    dict(type="versus", title="LA VERDAD", left=("SE DECÍA", "HACKERS"), right=("CUENTAS DE", "PRUEBA"),
         dur=4.6, source="Roblox Wiki; Dot Esports"),
    dict(type="stat", value=1, prefix="+", suffix=" M", label="JUGANDO A LA VEZ", sub="récord de 2025",
         dur=4.0, source="RoTrends; RoWatcher"),
    dict(type="question", q=["¿YA LO", "JUGASTE?"], options=["SÍ", "NO"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="las-leyendas-volvieron", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
