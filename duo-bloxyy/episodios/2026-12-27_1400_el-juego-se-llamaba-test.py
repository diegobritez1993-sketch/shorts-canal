"""Duo Bloxyy · 2026-12-27 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Lumber Tycoon 2 Wiki (Fandom) "Alpha Testing Stage": la fecha exacta de la alfa no se sabe (se cree junio o julio
de 2015); el juego se llamaba "Test" y tenía unos 5 jugadores por día; a fines de agosto de 2015 entró Quenty y llegaron
más jugadores; Defaultio, el creador, pasaba seguido y pedía ideas a los jugadores, y algunas entraron, como los paneles
de vidrio (Glass Panes); ya tenía la tienda Wood R Us, roble y cerezo, terreno para comprar y aserraderos.
RoTrends (ficha 2471084, dic. 2026): Lumber Tycoon 2, de Defaultio, 1,3 mil millones (1.3B) de visitas, 4,7 M de favoritos.
(No se da la fecha exacta de salida porque no está confirmada.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("ESTE JUEGO", "w"), ("SE LLAMABA", "w"), ('"TEST"', "y")],
         sizes=(140, 140, 230), icon="question", dur=3.4,
         vo="Este juego famoso se llamaba Test."),
    dict(type="stat", value=5, label="JUGADORES POR DÍA", sub="en su prueba de 2015", dur=3.6,
         source="Lumber Tycoon 2 Wiki · Alpha Testing Stage",
         vo="En dos mil quince lo probaban unos cinco jugadores por día."),
    dict(type="hook", kicker="EL NOMBRE REAL", lines=[("LUMBER", "y"), ("TYCOON 2", "y")],
         sizes=(200, 180), icon="cube", dur=3.4, source="RoTrends · creador: Defaultio",
         vo="Hoy lo conocés como Lomber Táicun dos."),
    dict(type="list", title="YA TENÍA", items=["TALAR ÁRBOLES", "ASERRADEROS", "TU TERRENO"],
         icons=["star", "cube", "check"], step=0.85, dur=4.2, source="Lumber Tycoon 2 Wiki · Alpha Testing Stage",
         vo="Ya podías talar árboles, usar aserraderos y comprar tu terreno."),
    dict(type="alert", lines=[("EL CREADOR", "w"), ("PEDÍA IDEAS", "y")], sizes=(130, 150),
         sub="así llegaron los vidrios", dur=4.0, source="Lumber Tycoon 2 Wiki · Alpha Testing Stage",
         vo="Su creador les pedía ideas a los jugadores. Así llegaron los vidrios."),
    dict(type="change", name="LUMBER TYCOON 2", label="DE PRUEBA A CLÁSICO", before="5 POR DÍA", after="1.300 M",
         up=True, note="de visitas en total", dur=4.0, source="RoTrends, dic. 2026",
         vo="De cinco por día a mil trescientos millones de visitas."),
    dict(type="question", q=["¿QUÉ IDEA", "LE DARÍAS?"], options=["UNA CASA", "UN AUTO", "OTRA"], dur=3.6,
         vo="¿Y vos, qué idea le darías? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-juego-se-llamaba-test", audio="musica")
if __name__ == "__main__": main(ep)
