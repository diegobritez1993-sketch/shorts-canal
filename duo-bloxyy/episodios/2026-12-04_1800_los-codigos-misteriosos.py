"""Duo Bloxyy · 2026-12-04 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuentes: Roblox Help Center, artículo del error 279: pasa cuando la app de Roblox y sus servidores no logran conectarse;
pasos: revisar la conexión, corregir la fecha y la hora del dispositivo, reiniciar, reinstalar la app.
Pro Game Guides "Roblox Error Codes List (and How to Fix Them)": 267 = te sacaron del juego con un script (lo pone el
creador del juego); 277 = se perdió la conexión con el servidor (cambio de IP, wifi apagado, problemas de internet);
529 = error HTTP, servidores de Roblox caídos o lentos."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("¿TE SALIÓ", "w"), ("ESTE NÚMERO?", "r")], sizes=(140, 130), sub="ERROR 279", dur=3.4),
    dict(type="trivia", q=["¿QUÉ SIGNIFICA", "EL ERROR 267?"], options=["A) UN HACKER", "B) TE ECHÓ EL JUEGO", "C) TE BANEÓ ROBLOX"],
         answer=1, dur=7.0, source="Pro Game Guides (lo activa un script del juego)"),
    dict(type="list", title="LOS OTROS CÓDIGOS", items=["279: NO CONECTA", "277: SE CORTÓ", "529: FALLA DE ROBLOX"],
         icons=["question", "alert", "lock"], step=0.7, dur=4.8, source="Roblox Help Center; Pro Game Guides"),
    dict(type="hook", kicker="LA VERDAD", lines=[("NO SON", "w"), ("MALDICIONES", "g"), ("NI HACKERS", "w")],
         sizes=(150, 150, 140), icon="check", dur=3.6),
    dict(type="hook", kicker="TRUCO PARA EL 279", lines=[("REVISÁ", "w"), ("INTERNET", "y"), ("Y LA HORA", "y")],
         sizes=(150, 150, 150), icon="clock", dur=4.0, source="Roblox Help Center (error 279)"),
    dict(type="question", q=["¿CUÁL TE", "SALIÓ MÁS?"], options=["279", "267", "529"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="los-codigos-misteriosos", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
