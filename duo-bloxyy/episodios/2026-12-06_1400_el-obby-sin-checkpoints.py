"""Duo Bloxyy · 2026-12-06 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Sportskeeda "10 things to know before playing Tower of Hell": hecho por YXCeptional Studios en 2018, "there are
no checkpoints within the tower" (si fallás volvés al inicio), tiempo límite (más corto en torres difíciles); al terminar
el tiempo te sacan y empezás de nuevo; después agregaron niveles al azar.
RoTrends (ficha del juego, dic. 2026): creado el 18/6/2018 por YXceptional Studios, 29,6 B (29.600 M) de visitas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE?", lines=[("TOWER OF HELL", "w"), ("NO TIENE", "w"), ("CHECKPOINTS", "r")],
         sizes=(130, 140, 140), icon="alert", dur=3.4),
    dict(type="list", title="LAS REGLAS", items=["SI TE CAÉS: AL INICIO", "TIEMPO LÍMITE", "NIVELES AL AZAR"],
         icons=["alert", "clock", "cube"], step=0.7, dur=4.6, source="Sportskeeda"),
    dict(type="alert", lines=[("SE ACABA", "w"), ("EL TIEMPO", "r")], sizes=(150, 150), sub="Y EMPEZÁS DE CERO", dur=3.4),
    dict(type="trivia", q=["¿CUÁNTAS VISITAS", "TIENE?"], options=["A) 300 M", "B) CASI 30.000 M", "C) 3.000 M"],
         answer=1, dur=7.0, source="RoTrends, dic. 2026"),
    dict(type="stat", title="TOWER OF HELL (2018)", value=29600, suffix=" M", label="DE VISITAS",
         sub="hecho por YXCeptional Studios", source="RoTrends, dic. 2026", dur=4.0),
    dict(type="question", q=["¿LLEGASTE", "A LA CIMA?"], options=["SÍ", "NUNCA"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-obby-sin-checkpoints", audio="musica")
if __name__ == "__main__": main(ep)
