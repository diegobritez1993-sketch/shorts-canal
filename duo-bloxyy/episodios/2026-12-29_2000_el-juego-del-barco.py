"""Duo Bloxyy · 2026-12-29 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: RoWatcher, ficha de Build A Boat For Treasure (consultada 28/12/2026): Chillz Studios, salió en noviembre de
2016, ~5.300 M de visitas. Family Gaming Database "Build A Boat for Treasure": salió el 2/11/2016 (Chillz Studios);
diseñás tu barco como quieras y bajás por un río esquivando obstáculos que lo pueden destruir; al llegar al final
ganás ítems y materiales; los materiales tienen peso y resistencia y se pueden hacer barcos que vuelan; misiones como
sobrevivir a ataques de dragones; equipos que comparten materiales."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("UN JUEGO", "w"), ("DONDE ARMÁS", "w"), ("TU BARCO", "y")],
         sizes=(130, 130, 200), icon="cube", dur=3.4),
    dict(type="stat", value=5300, suffix=" M", label="VISITAS", sub="Build A Boat For Treasure, desde 2016", dur=4.0,
         source="RoWatcher, dic. 2026"),
    dict(type="list", title="CÓMO SE JUEGA", items=["ARMÁ TU BARCO", "BAJÁ EL RÍO", "LLEGÁ AL TESORO"],
         icons=["cube", "alert", "gift"], step=0.85, dur=4.4, source="Family Gaming Database · Build A Boat"),
    dict(type="alert", lines=[("¡CUIDADO!", "r"), ("TU BARCO", "w"), ("SE ROMPE", "y")], sizes=(130, 130, 150),
         sub="obstáculos y hasta dragones", dur=4.0, source="Family Gaming Database · Build A Boat"),
    dict(type="hook", kicker="SECRETO", lines=[("HAY BARCOS", "w"), ("QUE VUELAN", "y")],
         sizes=(150, 170), icon="up", dur=3.6, source="Family Gaming Database · Build A Boat"),
    dict(type="question", q=["¿BARCO", "O AVIÓN?"], options=["BARCO", "AVIÓN"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-juego-del-barco", audio="musica")
if __name__ == "__main__": main(ep)
