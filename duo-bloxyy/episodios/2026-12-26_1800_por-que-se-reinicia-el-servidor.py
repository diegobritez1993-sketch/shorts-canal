"""Duo Bloxyy · 2026-12-26 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuente: Roblox Creator Hub "Release game updates" (create.roblox.com/docs/projects/update-games): al publicar una
actualización el creador puede reiniciar los servidores; Roblox deja de mandar jugadores a los servidores viejos y,
después de la espera configurada (de 1 a 60 minutos, para que la gente salga sola), los jugadores son teletransportados
automáticamente a la versión nueva; "todos los jugadores del mismo servidor viejo van al mismo servidor nuevo".
También puede no reiniciar: los servidores viejos se cierran cuando se vacían. Roblox usa el mismo aviso para
mantenimiento de su infraestructura (Enum.CloseReason.RobloxMaintenance)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("TE SACARON", "w"), ("DEL JUEGO", "y"), ("DE GOLPE", "r")],
         sizes=(150, 170, 180), icon="ghost", dur=3.6),
    dict(type="trivia", q=["¿QUIÉN", "TE SACÓ?"], options=["A) UN HACKER", "B) UNA ACTUALIZACIÓN", "C) UN BANEO"],
         answer=1, dur=7.0, source="Roblox Creator Hub · Release game updates"),
    dict(type="hook", kicker="LA VERDAD", lines=[("EL CREADOR", "w"), ("SUBIÓ COSAS", "y"), ("NUEVAS", "g")],
         sizes=(140, 150, 170), icon="star", dur=4.0, source="Roblox Creator Hub · Release game updates"),
    dict(type="list", title="QUÉ PASA", items=["SE CIERRA EL SERVIDOR VIEJO", "TE PASA AL NUEVO", "CON LA MISMA GENTE"],
         icons=["lock", "up", "check"], step=0.9, dur=4.6, source="Roblox Creator Hub · Release game updates"),
    dict(type="change", name="AVISO", label="A VECES TE AVISAN ANTES", before="1 MIN", after="60 MIN",
         up=True, note="el creador elige cuánto esperar", dur=4.2, source="Roblox Creator Hub · Release game updates"),
    dict(type="hook", kicker="CONSEJO", lines=[("NO ES BANEO:", "w"), ("VOLVÉ A ENTRAR", "y"), ("Y MIRÁ QUÉ CAMBIÓ", "g")],
         sizes=(130, 130, 110), icon="check", dur=3.4),
    dict(type="outro", dur=3.0),
], title="por-que-se-reinicia-el-servidor", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
