"""Duo Bloxyy · 2026-12-05 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: RoTrends, ficha del juego 47545 (consultada 5/12/2026): "Work at a Pizza Place", creador Dued1,
creado el 28/3/2008, 5,6 mil millones (5.6B) de visitas totales.
Sportskeeda "5 things to know about Roblox Work at a Pizza Place": hecho por Dued1 en 2008; roles de cajero,
cocinero, repartidor y gerente; con lo que ganás decorás tu casa."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ESTE JUEGO", "w"), ("TIENE", "w"), ("18 AÑOS", "y")],
         sizes=(150, 140, 210), icon="trophy", dur=3.6,
         vo="Este juego de Roblox tiene dieciocho años."),
    dict(type="hook", kicker="SE LLAMA", lines=[("WORK AT A", "w"), ("PIZZA PLACE", "y")],
         sizes=(130, 140), icon="cube", dur=3.6,
         vo="Se llama Uork at a Pitsa Pleis."),
    dict(type="hook", kicker="LO SUBIÓ DUED1", lines=[("EL 28 DE", "w"), ("MARZO", "y"), ("DE 2008", "y")],
         sizes=(130, 160, 160), icon="clock", dur=4.0, source="RoTrends (ficha del juego)",
         vo="Lo subió Dued uan en marzo de dos mil ocho."),
    dict(type="list", title="ELEGÍS TU PUESTO", items=["CAJERO", "COCINERO", "REPARTIDOR", "GERENTE"],
         icons=["chat", "star", "cube", "trophy"], step=0.6, dur=4.6, source="Sportskeeda",
         vo="Elegís ser cajero, cocinero, repartidor o gerente."),
    dict(type="stat", title="Y HOY TIENE", value=5600, prefix="+", suffix=" M", label="DE VISITAS",
         sub="más de cinco mil millones", source="RoTrends, diciembre 2026", dur=4.0,
         vo="Y ya pasó los cinco mil seiscientos millones de visitas."),
    dict(type="question", q=["¿QUÉ PUESTO", "ELEGÍS VOS?"], options=["COCINERO", "REPARTIDOR", "GERENTE"], dur=4.2,
         vo="¿Qué puesto elegís vos? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-juego-de-18-anos", audio="musica")
if __name__ == "__main__": main(ep)
