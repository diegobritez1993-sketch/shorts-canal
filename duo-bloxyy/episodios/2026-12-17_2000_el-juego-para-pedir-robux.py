"""Duo Bloxyy · 2026-12-17 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Distractify (A. Jones, 6/2/2023): PLS DONATE salió el 5/2/2022; reclamás un puesto (stand), ponés un mensaje y
los demás te donan Robux comprando tus Game Passes o ropa; es legítimo. RoWatcher News (act. 6/12/2026): creador Hazem,
4.930 M de visitas. RoTrends (dic. 2026): creado 5/2/2022, 5.300 M de visitas.
Pro Game Guides (20/2/2023): el creador de PLS DONATE pagó un cartel en Times Square (Nueva York) el sábado 18/2/2023.
"Robux gratis" fuera de los juegos = estafa (Roblox, ya usado en el historial #27)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("UN JUEGO", "w"), ("PARA PEDIR", "w"), ("ROBUX", "g")],
         sizes=(140, 140, 210), icon="gift", dur=3.4),
    dict(type="hook", kicker="PLS DONATE · 2022", lines=[("PONÉS UN", "w"), ("PUESTO", "y"), ("Y TE DONAN", "w")],
         sizes=(130, 190, 130), icon="cube", dur=4.0, source="Distractify, 6/2/2023"),
    dict(type="trivia", q=["¿QUÉ PAGÓ", "SU CREADOR?"], options=["A) UN AUTO DE LUJO", "B) UN CARTEL EN NUEVA YORK", "C) UNA ISLA"],
         answer=1, dur=7.0, source="Pro Game Guides, 20/2/2023 (Times Square)"),
    dict(type="stat", value=4900, prefix="+", suffix=" M", label="DE VISITAS", sub="desde febrero de 2022",
         dur=4.2, source="RoWatcher; RoTrends, dic. 2026"),
    dict(type="alert", lines=[("SOLO", "w"), ("ADENTRO", "y"), ("DEL JUEGO", "w")], sizes=(120, 150, 120),
         sub="afuera, los «Robux gratis» son estafa", dur=4.0),
    dict(type="question", q=["¿DONASTE", "ALGUNA VEZ?"], options=["SÍ", "NO"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-juego-para-pedir-robux", audio="musica")
if __name__ == "__main__": main(ep)
