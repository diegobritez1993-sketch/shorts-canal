"""Duo Bloxyy · 2027-01-01 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox Help Center "What is lag?" (en.help.roblox.com/hc/en-us/articles/203314150): el lag hace que la
experiencia se trabe o vaya lenta y los jugadores parezcan "warpear" (saltar de lugar). Tipos: lag de red (conexión lenta
o inestable: los demás jugadores saltan de lugar y las acciones tardan), lag de gráficos (el equipo no da: imagen a
saltos) y lag del sistema (otras apps usan recursos). Consejos: bajar la calidad gráfica (Esc → Configuración → sacar
Automático), cerrar apps que no uses."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿POR QUÉ", "w"), ("SE TELE-", "w"), ("TRANSPORTAN?", "y")],
         sizes=(150, 160, 150), icon="question", dur=3.6),
    dict(type="alert", lines=[("¿UN HACKER?", "w"), ("¿UN PODER?", "r")], sizes=(140, 140),
         sub="jugadores que saltan de lugar", dur=3.8),
    dict(type="trivia", q=["¿QUÉ ES", "EN REALIDAD?"], options=["A) UN HACK", "B) LAG", "C) UN BUG"],
         answer=1, dur=7.0, source="Roblox Help Center · What is lag?"),
    dict(type="list", title="3 TIPOS DE LAG", items=["RED: SALTAN", "GRÁFICOS: A SALTOS", "SISTEMA: OTRAS APPS"],
         icons=["alert", "star", "clock"], step=0.9, dur=4.8, source="Roblox Help Center · What is lag?"),
    dict(type="hook", kicker="QUÉ HACER", lines=[("BAJÁ GRÁFICOS", "y"), ("Y CERRÁ APPS", "w")],
         sizes=(130, 130), icon="check", dur=4.0, source="Roblox Help Center · What is lag?"),
    dict(type="question", q=["¿TE PASA", "SEGUIDO?"], options=["SÍ, SIEMPRE", "CASI NUNCA"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="por-que-se-teletransportan", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
