"""Duo Bloxyy · 2026-12-13 20:00 · Historia · SOLO TEXTO + MÚSICA
Fuentes: Newsweek (2018) "Roblox Ready Player One Dominus event": empezó el 12/3/2018; 3 llaves en orden: Cobre
(Jailbreak), Jade (Phantom Forces), Cristal (Hexaria); el primero en completar la misión final ganaba un sombrero
Dominus de edición limitada (dorado); la película se estrenó el 29/3/2018.
Kotaku (6/4/2018) "Ready Player One-Themed Roblox Event Becomes A Big Mess": desafío final el 3/4/2018 dentro del
Egg Hunt, con un quiz de 10 preguntas; un bug congeló a los jugadores ~2 horas; R0cu fue declarado ganador;
otros jugadores dijeron que habían terminado antes."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("UN PREMIO", "w"), ("PARA UNA SOLA", "w"), ("PERSONA", "y")],
         sizes=(150, 130, 180), icon="trophy", dur=3.6),
    dict(type="hook", kicker="MARZO DE 2018", lines=[("EVENTO DE LA", "w"), ("PELÍCULA", "y"), ("READY PLAYER ONE", "w")],
         sizes=(120, 160, 100), icon="star", dur=4.0, source="Newsweek, 2018"),
    dict(type="list", title="3 LLAVES ESCONDIDAS", items=["COBRE: JAILBREAK", "JADE: PHANTOM FORCES", "CRISTAL: HEXARIA"],
         icons=["lock", "lock", "lock"], step=0.8, dur=5.0, source="Newsweek, 2018"),
    dict(type="hook", kicker="EL PREMIO", lines=[("UN DOMINUS", "y"), ("DORADO ÚNICO", "w")], sizes=(160, 120),
         icon="trophy", dur=4.0, source="Newsweek, 2018"),
    dict(type="alert", lines=[("FINAL: UN QUIZ", "w"), ("¡Y UN BUG!", "r")], sizes=(110, 160),
         sub="JUGADORES CONGELADOS ~2 HORAS", source="Kotaku, 6/4/2018", dur=4.2),
    dict(type="hook", kicker="3 DE ABRIL DE 2018", lines=[("GANÓ", "w"), ("R0CU", "y")], sizes=(150, 200),
         icon="question", dur=4.2, source="Kotaku, 6/4/2018"),
    dict(type="outro", dur=3.0),
], title="el-dominus-de-la-pelicula", audio="musica")
if __name__ == "__main__": main(ep)
