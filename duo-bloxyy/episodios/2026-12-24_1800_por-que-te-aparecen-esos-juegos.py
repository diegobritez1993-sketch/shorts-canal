"""Duo Bloxyy · 2026-12-24 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox Creator Hub, "Discovery" (create.roblox.com/docs/discovery): "Recomendados para vos" funciona en dos
etapas (Retrieval y Ranking) y el orden es personal para cada usuario. Señales más importantes: play-through rate y
tiempo de juego por usuario (con tope de 60 minutos por usuario, por juego, por día); importantes: días que volvés a
jugar (día 1, días 2-7, 8-28), días de juego intencional con amigos (unirte, invitar, servidores privados) y gasto.
Señal negativa: "first-play bounce rate" (irte en menos de 60 segundos o entre 61 y 180 s la primera vez)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO RESUELTO", lines=[("¿POR QUÉ", "w"), ("TE APARECEN", "w"), ("ESOS JUEGOS?", "r")],
         sizes=(150, 140, 150), icon="question", dur=3.6),
    dict(type="trivia", q=["¿QUÉ CUENTA MÁS", "PARA ROBLOX?"], options=["A) LOS LIKES", "B) SI LO JUGÁS", "C) EL NOMBRE"],
         answer=1, dur=7.0, source="Roblox Creator Hub · Discovery"),
    dict(type="list", title="LO QUE MIRA", items=["CUÁNTO JUGÁS", "SI VOLVÉS OTRO DÍA", "SI JUGÁS CON AMIGOS"],
         icons=["clock", "check", "chat"], step=0.8, dur=4.6, source="Roblox Creator Hub · Discovery"),
    dict(type="stat", title="PERO CUENTA HASTA", value=60, label="MINUTOS POR DÍA", sub="por juego y por jugador",
         dur=4.2, source="Roblox Creator Hub · Discovery"),
    dict(type="alert", lines=[("¿TE VAS EN", "w"), ("MENOS DE", "w"), ("1 MINUTO?", "r")], sizes=(120, 120, 150),
         sub="cuenta en contra del juego", dur=4.2, source="Roblox Creator Hub · Discovery"),
    dict(type="hook", kicker="LA VERDAD", lines=[("NO ES MAGIA:", "w"), ("ES TU FORMA", "y"), ("DE JUGAR", "y")],
         sizes=(130, 150, 150), icon="ghost", dur=3.6),
    dict(type="outro", dur=3.0),
], title="por-que-te-aparecen-esos-juegos", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
