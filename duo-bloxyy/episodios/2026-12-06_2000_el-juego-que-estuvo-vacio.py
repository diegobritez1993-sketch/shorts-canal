"""Duo Bloxyy · 2026-12-06 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Wikipedia "Natural Disaster Survival" (copia 2023): creado por Stickmasterluke; "It was an empty place slot
from March 2008 to around November 2011"; renombrado "Disaster Testing" ~nov. 2011; versión completa 4/12/2011;
desastres como tsunami, tornado, erupción volcánica, lluvia de meteoritos, inundación repentina ("Flash Flood is
considered one of the toughest disasters"). RoWatcher / RoTrends (dic. 2026): unos 4.575 M / 4,6 B de visitas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("ESTE JUEGO", "w"), ("ESTUVO VACÍO", "w"), ("+3 AÑOS", "r")],
         sizes=(140, 140, 170), icon="clock", dur=3.6,
         vo="Este juego famoso estuvo vacío más de tres años."),
    dict(type="hook", kicker="2008", lines=[("UN LUGAR", "w"), ("VACÍO", "r")], sizes=(160, 190), icon="cube", dur=3.4,
         source="Wikipedia", vo="En dos mil ocho era solo un lugar vacío."),
    dict(type="hook", kicker="DICIEMBRE 2011", lines=[("NATURAL DISASTER", "w"), ("SURVIVAL", "g")], sizes=(110, 150),
         icon="star", dur=3.8, source="Wikipedia · creado por Stickmasterluke",
         vo="En diciembre de dos mil once salió Nátural Disáster Survaival."),
    dict(type="list", title="LOS DESASTRES", items=["TSUNAMI", "TORNADO", "VOLCÁN", "METEORITOS"],
         icons=["alert", "alert", "alert", "alert"], step=0.6, dur=4.4, source="Wikipedia",
         vo="Tsunamis, tornados, volcanes y lluvia de meteoritos."),
    dict(type="stat", title="HOY TIENE", value=4500, prefix="+", suffix=" M", label="DE VISITAS",
         source="RoWatcher, dic. 2026", dur=4.0, vo="Hoy tiene más de cuatro mil quinientos millones de visitas."),
    dict(type="hook", kicker="DE LOS MÁS DIFÍCILES", lines=[("LA", "w"), ("INUNDACIÓN", "r")], sizes=(150, 150),
         icon="alert", dur=3.6, source="Wikipedia", vo="Y dicen que la inundación es de los más difíciles."),
    dict(type="question", q=["¿CUÁL TE", "GANA SIEMPRE?"], options=["INUNDACIÓN", "TORNADO"], dur=4.0,
         vo="¿Y a vos cuál te gana siempre? Comentá."),
    dict(type="outro", dur=2.8),
], title="el-juego-que-estuvo-vacio", audio="musica")
if __name__ == "__main__": main(ep)
