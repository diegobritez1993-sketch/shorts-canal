"""Duo Bloxyy · 2026-12-09 14:00 · Historia · VOZ IA + MÚSICA
Fuente: Wikipedia "List of Roblox games" (sección MeepCity): creado por Alex Binello; juego tipo MMO con "noted
similarities to Club Penguin and Toontown Online"; mascotas personalizables llamadas "Meeps"; "MeepCity was the first
game on Roblox to pass 1 billion total visits"; promedio de 100.000 jugadores a la vez en julio de 2018; en 2018 Binello
dijo que el juego ganaba lo suficiente para pagar a dos empleados y ayudar a su mamá y su hermano."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("EL PRIMER", "w"), ("JUEGO DE", "w"), ("1.000 MILLONES", "y")],
         sizes=(150, 150, 130), icon="trophy", dur=3.8,
         vo="¿Cuál fue el primer juego de Roblox en llegar a mil millones de visitas?"),
    dict(type="hook", kicker="LA RESPUESTA", lines=[("MEEPCITY", "y")], sizes=(190,),
         icon="star", dur=3.6, source="Wikipedia, List of Roblox games",
         vo="Fue Míp Siti. El primero en pasar esa marca."),
    dict(type="list", title="¿QUÉ TENÍA?", items=["CASAS PARA DECORAR", "MASCOTAS: LOS MEEPS", "ESTILO CLUB PENGUIN"],
         icons=["cube", "star", "check"], step=0.8, dur=4.8, source="Wikipedia, List of Roblox games",
         vo="Tenía mascotas llamadas Míps, y se parecía a Club Pénguin."),
    dict(type="stat", value=100000, label="A LA VEZ", sub="promedio de jugadores, julio de 2018",
         source="Wikipedia, List of Roblox games", dur=4.2,
         vo="En julio de dos mil dieciocho tenía cien mil jugadores a la vez."),
    dict(type="hook", kicker="SU CREADOR", lines=[("PAGABA A", "w"), ("2 EMPLEADOS", "y"), ("Y A SU FAMILIA", "g")],
         sizes=(130, 150, 120), icon="gift", dur=4.4, source="Alex Binello, 2018 (vía Wikipedia)",
         vo="Su creador, Alex Binelo, contó que le alcanzaba para pagar dos empleados y ayudar a su familia."),
    dict(type="question", q=["¿JUGASTE", "MEEPCITY?"], options=["SÍ, MUCHO", "NUNCA"], dur=4.0,
         vo="¿Jugaste Míp Siti? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-primer-juego-de-mil-millones", audio="musica")
if __name__ == "__main__": main(ep)
