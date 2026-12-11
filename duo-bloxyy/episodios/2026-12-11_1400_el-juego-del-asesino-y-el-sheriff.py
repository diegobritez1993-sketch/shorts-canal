"""Duo Bloxyy · 2026-12-11 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Murder Mystery 2 Wiki (Fandom) "Murder Mystery": el Murder Mystery original lo creó Nikilis el 18/1/2014
(beta al día siguiente) y fue "renamed and replaced by Murder Mystery 2 in December of 2014".
RoWatcher (23/2/2025) "How Nikilis Keeps Murder Mystery 2 Alive...": desarrollador solo; rondas de 12 jugadores:
1 Asesino (cuchillo), 1 Sheriff (pistola), el resto Inocentes; si el Sheriff muere, un Inocente puede agarrar la
pistola y volverse el Héroe; 10 M de visitas en 3 meses; juego más visitado de Roblox en febrero 2017.
RoTrends (ficha del juego, dic. 2026): creado el 18/1/2014 por Nikilis, 32.700 M de visitas (32.7B)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("UN CUCHILLO,", "w"), ("UNA PISTOLA", "y"), ("Y 10 INOCENTES", "r")],
         sizes=(140, 150, 120), icon="question", dur=3.6,
         vo="Un cuchillo, una pistola y diez inocentes. ¿Sabés qué juego es?"),
    dict(type="hook", kicker="ENERO DE 2014", lines=[("MURDER", "w"), ("MYSTERY", "y"), ("LO HIZO NIKILIS", "w")],
         sizes=(160, 160, 110), icon="cube", dur=4.0, source="Murder Mystery 2 Wiki; RoTrends",
         vo="Murder Mystery lo creó Nikílis en enero de dos mil catorce, trabajando solo."),
    dict(type="list", title="LOS 3 PAPELES", items=["ASESINO: CUCHILLO", "SHERIFF: PISTOLA", "INOCENTES: ¡ESCONDETE!"],
         icons=["alert", "star", "ghost"], step=0.7, dur=4.6, source="RoWatcher, 2025",
         vo="En cada ronda hay un asesino, un sheriff, y todos los demás son inocentes."),
    dict(type="alert", lines=[("SI CAE EL SHERIFF...", "w"), ("NACE EL HÉROE", "y")], sizes=(96, 140),
         sub="UN INOCENTE AGARRA LA PISTOLA", source="RoWatcher, 2025", dur=4.2,
         vo="Y si cae el sheriff, un inocente puede agarrar la pistola y ser el héroe."),
    dict(type="stat", title="HOY TIENE", value=32700, suffix=" M", label="DE VISITAS", sub="se volvió \"Murder Mystery 2\" en diciembre de 2014",
         source="RoTrends, dic. 2026", dur=4.4,
         vo="En diciembre pasó a llamarse Murder Mystery dos, y hoy pasa los treinta y dos mil millones de visitas."),
    dict(type="question", q=["¿QUÉ PAPEL", "TE TOCA MÁS?"], options=["ASESINO", "SHERIFF", "INOCENTE"], dur=4.2,
         vo="¿Y a vos qué papel te toca más? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-juego-del-asesino-y-el-sheriff", audio="musica")
if __name__ == "__main__": main(ep)
