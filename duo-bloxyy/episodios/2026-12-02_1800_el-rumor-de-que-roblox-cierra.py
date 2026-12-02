"""Duo Bloxyy · 2026-12-02 18:00 · Misterios y leyendas · SOLO TEXTO + MISTERIO
Fuentes: IBTimes UK (21/8/2025): post viral en X (18/8/2025) decía que Roblox cerraba para siempre el 1 de septiembre de 2025;
falso. Roblox en X (14/1/2020): "Let's set things straight: Roblox isn't 'shutting down.'"; el bulo vuelve cada uno o dos años.
Lead Stories (17/12/2025): post de una cuenta de PARODIA (16/12/2025) "Roblox is Shutting Down On January 1st" con un
"Official Announcment" falso (con faltas de ortografía); no hubo ningún anuncio en el newsroom de Roblox."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("ROBLOX", "w"), ("VA A CERRAR", "r")], sizes=(150, 150), sub="¿ES VERDAD?", dur=3.6),
    dict(type="hook", kicker="EL RUMOR DECÍA", lines=[("CIERRA EL", "w"), ("1 DE SEPTIEMBRE", "y"), ("DE 2025", "w")],
         sizes=(130, 120, 150), icon="clock", dur=4.2, source="IBTimes UK, 2025"),
    dict(type="hook", kicker="Y VOLVIÓ", lines=[("AHORA DECÍA:", "w"), ("1 DE ENERO", "y"), ("DE 2026", "w")],
         sizes=(120, 160, 150), icon="ghost", dur=4.0, source="Lead Stories, dic. 2025"),
    dict(type="list", title="LAS PISTAS DEL FALSO", items=["CUENTA DE PARODIA", "\"ANUNCIO OFICIAL\"", "CON FALTAS", "NADA EN LA WEB DE ROBLOX"],
         icons=["alert", "chat", "question", "lock"], step=0.6, dur=5.0, source="Lead Stories, 2025"),
    dict(type="hook", kicker="LA VERDAD", lines=[("ROBLOX ACLARÓ:", "w"), ("NO VA", "g"), ("A CERRAR", "g")],
         sizes=(120, 160, 160), icon="check", dur=4.2, source="Roblox en X (2020), vía IBTimes UK"),
    dict(type="question", q=["¿TE LLEGÓ", "ESE RUMOR?"], options=["SÍ, ME ASUSTÉ", "NUNCA"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="el-rumor-de-que-roblox-cierra", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
