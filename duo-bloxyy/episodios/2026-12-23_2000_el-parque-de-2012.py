"""Duo Bloxyy · 2026-12-23 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: RoTrends (ficha 31970568, dic. 2026): Theme Park Tycoon 2, creador Den_S, creado el 2/1/2012, 1.6B visitas,
6.1M favoritos. RoWatcher (22/12/2026): publicado en enero de 2012, 1.6B visitas; construís tu parque solo o con amigos,
montañas rusas, juegos y cientos de decoraciones. Xbox Wire (22/1/2019, Mike Nelson): llega a Xbox One; terreno propio,
puestos de comida, juegos y montañas rusas; los visitantes tienen hambre y sed, más felices = más plata."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("THEME PARK", "y"), ("TYCOON 2", "y"), ("ES DE 2012", "w")],
         sizes=(170, 190, 140), icon="trophy", dur=3.6, source="RoTrends · creado por Den_S el 2/1/2012"),
    dict(type="list", title="ARMÁS TU PARQUE", items=["MONTAÑAS RUSAS", "PUESTOS DE COMIDA", "SOLO O CON AMIGOS"],
         icons=["star", "gift", "cube"], step=0.8, dur=4.6, source="Xbox Wire, 22/1/2019"),
    dict(type="change", name="LOS VISITANTES", label="TIENEN HAMBRE Y SED", before="ENOJADOS", after="FELICES", up=True,
         note="más felices = más plata para tu parque", dur=4.4, source="Xbox Wire, 22/1/2019"),
    dict(type="trivia", q=["¿CUÁNTAS VISITAS", "TIENE?"], options=["A) 16 MILLONES", "B) 160 MILLONES", "C) 1.600 MILLONES"],
         answer=2, dur=7.0, source="RoTrends / RoWatcher, dic. 2026"),
    dict(type="hook", kicker="ENERO DE 2019", lines=[("TAMBIÉN", "w"), ("LLEGÓ A", "w"), ("XBOX ONE", "g")],
         sizes=(150, 150, 200), icon="check", dur=3.8, source="Xbox Wire, 22/1/2019"),
    dict(type="outro", dur=3.0),
], title="el-parque-de-2012", audio="musica")
if __name__ == "__main__": main(ep)
