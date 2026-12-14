"""Duo Bloxyy · 2026-12-14 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: BusinessWire (comunicado de Voldex, 4/2/2025): "Voldex Acquires Brookhaven, the Most Visited Game on Roblox";
Brookhaven con 60 mil millones de visitas y más de 120 millones de jugadores por mes; creado por Wolfpaq.
PocketGamer.biz (5/2/2025): compra por un monto no revelado; Wolfpaq creó Brookhaven en 2020; Voldex pasa a +145 M
de usuarios mensuales (el mayor desarrollador de Roblox por audiencia, según la propia Voldex)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("BROOKHAVEN", "y"), ("FUE", "w"), ("VENDIDO", "r")],
         sizes=(150, 150, 190), icon="question", dur=3.6),
    dict(type="hook", kicker="LO CREÓ", lines=[("WOLFPAQ", "y"), ("EN 2020", "w")], sizes=(170, 150),
         icon="cube", dur=3.4, source="PocketGamer.biz, 2025"),
    dict(type="trivia", q=["¿QUIÉN", "LO COMPRÓ?"], options=["A) ROBLOX", "B) UN ESTUDIO", "C) UN YOUTUBER"],
         answer=1, dur=7.0, source="BusinessWire, 4/2/2025"),
    dict(type="change", name="FEBRERO 2025", label="NUEVO DUEÑO", before="WOLFPAQ", after="VOLDEX", up=True,
         note="precio: secreto", source="BusinessWire; PocketGamer.biz", dur=4.4),
    dict(type="list", title="EN ESE MOMENTO", items=["60.000 M DE VISITAS", "+120 M POR MES", "EL MÁS VISITADO"],
         icons=["star", "up", "trophy"], step=0.7, dur=4.4, source="BusinessWire (Voldex), 2025"),
    dict(type="question", q=["¿JUGÁS", "BROOKHAVEN?"], options=["TODOS LOS DÍAS", "A VECES", "NUNCA"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="brookhaven-fue-vendido", audio="musica")
if __name__ == "__main__": main(ep)
