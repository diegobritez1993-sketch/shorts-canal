"""Duo Bloxyy · 2026-12-28 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox DevForum "Experience Join Improvements: Server Size, Join Queues and Social Slots Reservations"
(13/4/2023, act. 26/4 y 11/5/2023): servidores de hasta 200 jugadores para todos los creadores (700 solo en beta);
fila de espera (join queue) para servidores llenos desde marzo de 2023 (-3% de intentos fallidos); "social slots"
= lugares reservados en el servidor para amigos de los jugadores, para aumentar la chance de jugar juntos; en lugares
de hasta 100 jugadores, como máximo 20 lugares sociales (más de 100: hasta el 20%). No es garantía: aumenta la chance."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("DICE «LLENO»", "r"), ("PERO ENTRÁS", "w"), ("CON TU AMIGO", "y")],
         sizes=(150, 130, 140), icon="question", dur=3.8),
    dict(type="alert", lines=[("«ESTE SERVIDOR", "w"), ("ESTÁ LLENO»", "r")], sizes=(110, 140),
         sub="¿Y CÓMO ENTRASTE?", dur=4.0),
    dict(type="hook", kicker="LA VERDAD", lines=[("HAY LUGARES", "w"), ("GUARDADOS", "y"), ("PARA AMIGOS", "w")],
         sizes=(130, 170, 130), icon="lock", dur=4.2, source="Roblox DevForum, 13/4/2023"),
    dict(type="stat", value=20, label="LUGARES PARA AMIGOS", sub="como máximo, en servidores de hasta 100", dur=4.2,
         source="Roblox DevForum, 11/5/2023"),
    dict(type="list", title="ADEMÁS", items=["FILA DE ESPERA", "HASTA 200 POR SERVIDOR", "NO ES UN BUG"],
         icons=["clock", "up", "check"], step=0.9, dur=4.4, source="Roblox DevForum, 13/4/2023"),
    dict(type="hook", kicker="OJO", lines=[("NO SIEMPRE", "w"), ("HAY LUGAR:", "w"), ("PROBÁ DE NUEVO", "y")],
         sizes=(130, 130, 120), icon="alert", dur=3.6),
    dict(type="outro", dur=3.0),
], title="el-servidor-lleno", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
