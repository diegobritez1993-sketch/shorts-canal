"""Duo Bloxyy · 2026-11-30 18:00 · Misterios y leyendas · SOLO TEXTO + MISTERIO
Fuentes: Gamertweak "Jenna Roblox Hacker" (2022, act. 2023): la leyenda dice que Jenna era una jugadora de 2017 que
hackeaba cuentas, y el rumor dice que "vuelve" a hackear cuentas de chicas; no hay reconocimiento de fuentes oficiales de
Roblox; el perfil "AGirlJennifer" estaría hecho para una película/juego de terror de la comunidad ("The Oder").
Touch Tap Play "Is Jenna the Roblox hacker real?": "first talked about in 2017"; "not a single confirmed case of hacking";
Roblox nunca mencionó víctimas; la fecha del "regreso" pasó sin nuevas víctimas.
Se cuenta como LEYENDA de la comunidad, con la verdad al final. Consejo: nunca dar la contraseña."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("¿JENNA", "w"), ("LA HACKER?", "r")], sizes=(140, 150), sub="¿ES REAL?", dur=3.6),
    dict(type="hook", kicker="LA LEYENDA DICE", lines=[("UNA JUGADORA", "w"), ("QUE HACKEABA", "w"), ("CUENTAS", "r")],
         sizes=(120, 120, 170), icon="ghost", dur=4.2, source="Touch Tap Play; Gamertweak"),
    dict(type="list", title="EL RUMOR", items=["EMPEZÓ EN 2017", "\"VUELVE\" CADA TANTO", "ATACA CUENTAS", "DE CHICAS"],
         icons=["clock", "ghost", "lock", "alert"], step=0.6, dur=5.0, source="Touch Tap Play; Gamertweak"),
    dict(type="stat", title="HACKEOS DE JENNA", value=0, label="CONFIRMADOS", sub="Roblox nunca habló de víctimas",
         dur=4.4, source="Touch Tap Play"),
    dict(type="hook", kicker="LA VERDAD", lines=[("ERA UNA", "w"), ("HISTORIA", "y"), ("INVENTADA", "y")],
         sizes=(130, 160, 160), icon="check", dur=4.2, source="Gamertweak; Touch Tap Play"),
    dict(type="question", q=["¿TE CONTARON", "LO DE JENNA?"], options=["SÍ", "RECIÉN AHORA"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="la-leyenda-de-jenna", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
