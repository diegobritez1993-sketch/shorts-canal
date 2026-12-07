"""Duo Bloxyy · 2026-12-07 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuente: Roblox DevForum ("Remove the 20 minutes idle kick"; "Stop disconnecting players when they idled for 20
minutes"; "Bypass AFK 20 mins"): Roblox trae incorporado que los jugadores inactivos 20 minutos se desconectan
("something that's built into Roblox in which players get kicked if they were inactive for 20 minutes")."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("TE FUISTE", "w"), ("Y TE SACÓ", "r")], sizes=(150, 150), sub="¿UN HACKER?", dur=3.6,
         vo="Te fuiste un rato y Roblox te sacó del juego."),
    dict(type="hook", kicker="MUCHOS PIENSAN", lines=[("FUE UN", "w"), ("HACKER", "r")], sizes=(150, 190),
         icon="ghost", dur=3.2, vo="Muchos piensan que fue un hacker."),
    dict(type="stat", title="LA VERDAD", value=20, label="MINUTOS", sub="sin moverte = te desconecta",
         source="Roblox DevForum", dur=4.2, vo="La verdad: si pasás veinte minutos sin moverte, te desconecta."),
    dict(type="hook", kicker="ES AUTOMÁTICO", lines=[("VIENE CON", "w"), ("ROBLOX", "y")], sizes=(150, 180),
         icon="clock", dur=3.6, source="Roblox DevForum", vo="Es una regla que ya viene incluida en Roblox."),
    dict(type="hook", kicker="NO ES UN BANEO", lines=[("VOLVÉ A", "w"), ("ENTRAR", "g")], sizes=(160, 190),
         icon="check", dur=3.8, vo="No es un baneo: podés volver a entrar."),
    dict(type="hook", kicker="CONSEJO", lines=[("SI TE VAS", "w"), ("SALÍ VOS", "w"), ("DEL JUEGO", "y")],
         sizes=(150, 150, 150), icon="alert", dur=3.8, vo="Consejo: si te vas a ir, mejor salí vos del juego."),
    dict(type="question", q=["¿TE SACÓ", "ALGUNA VEZ?"], options=["SÍ", "NUNCA"], dur=3.8,
         vo="¿A vos te sacó alguna vez? Comentá."),
    dict(type="outro", dur=2.8),
], title="por-que-te-saca-a-los-20-minutos", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
