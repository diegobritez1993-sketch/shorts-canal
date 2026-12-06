"""Duo Bloxyy · 2026-12-06 18:00 · Misterios y leyendas · SOLO TEXTO + MISTERIO
Fuente: Sportskeeda "8 scariest Roblox myths & legends": la Familia Cult, grupo de cuentas "conocido por actos
peculiares"; la leyenda dice que MarthaCult era la esposa de SmithCult y que tenían dos hijos; "RM Group created this
family in 2012" y sus cuentas se cerraron en 2014. Los myths son cuentas creadas por jugadores para contar historias."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("LA FAMILIA", "w"), ("CULT", "r")], sizes=(140, 190), sub="UNA LEYENDA DE ROBLOX", dur=3.4),
    dict(type="hook", kicker="LA LEYENDA", lines=[("UNA FAMILIA", "w"), ("DE CUENTAS", "w"), ("MISTERIOSAS", "r")],
         sizes=(140, 140, 140), icon="ghost", dur=3.4),
    dict(type="list", title="LOS NOMBRES", items=["SMITHCULT", "MARTHACULT", "Y SUS 2 HIJOS"],
         icons=["ghost", "ghost", "ghost"], step=0.7, dur=4.4, source="Sportskeeda"),
    dict(type="hook", kicker="SE DECÍA QUE", lines=[("HACÍAN COSAS", "w"), ("MUY RARAS", "r")], sizes=(130, 150),
         icon="question", dur=3.2),
    dict(type="versus", title="LA VERDAD", left=("CREADA", "2012"), right=("CERRADA", "2014"), dur=4.2,
         source="Sportskeeda"),
    dict(type="hook", kicker="LA VERDAD", lines=[("LA INVENTÓ", "w"), ("UN GRUPO", "w"), ("DE JUGADORES", "g")],
         sizes=(140, 140, 130), icon="check", dur=3.6, source="Sportskeeda"),
    dict(type="question", q=["¿CONOCÍAS", "ESTA LEYENDA?"], options=["SÍ", "NI IDEA"], dur=4.0),
    dict(type="outro", dur=2.8),
], title="la-familia-cult", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
