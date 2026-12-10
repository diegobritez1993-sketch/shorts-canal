"""Duo Bloxyy · 2026-12-10 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuente: Wikipedia "Dress to Impress (video game)" (cita a Daily Dot 3/10/2024, Kotaku 14/8/2024, NYT 15/9/2024,
Eurogamer 1/9/2024, Game Rant 8/10/2024): la creadora, Gigi, empezó a desarrollarlo a los 14 años; salió el 11/11/2023;
te dan un tema y tenés 360 segundos para armar el look; desfile y votos de 1 a 5 estrellas, podio de 3;
más de 651.000 jugadores a la vez tras la actualización de agosto 2024; en los Roblox Innovation Awards 2024 ganó
3 premios (Builderman Choice of Excellence, Best Creative Direction, Best New Experience)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="DRESS TO IMPRESS", lines=[("LO EMPEZÓ", "w"), ("UNA CHICA", "y"), ("DE 14 AÑOS", "r")],
         sizes=(140, 170, 160), icon="star", dur=3.6, source="Kotaku / Daily Dot, 2024"),
    dict(type="list", title="CÓMO SE JUEGA", items=["TE DAN UN TEMA", "6 MINUTOS PARA VESTIRTE", "DESFILÁS", "TE VOTAN DE 1 A 5"],
         icons=["question", "clock", "star", "trophy"], step=0.7, dur=4.8, source="Game Rant / Eurogamer, 2024"),
    dict(type="hook", kicker="11 DE NOVIEMBRE DE 2023", lines=[("SALIÓ", "w"), ("Y EXPLOTÓ", "y")], sizes=(160, 170),
         icon="up", dur=3.6, source="Wikipedia / Roblox"),
    dict(type="stat", title="AGOSTO 2024", value=651000, prefix="+", label="JUGANDO A LA VEZ",
         sub="después de una gran actualización", source="New York Times, 15/9/2024", dur=4.6),
    dict(type="hook", kicker="PREMIOS DE ROBLOX 2024", lines=[("GANÓ 3", "y"), ("PREMIOS", "w"), ("EN UNA NOCHE", "w")],
         sizes=(180, 150, 120), icon="trophy", dur=3.8, source="Roblox Innovation Awards 2024 (NYT)"),
    dict(type="question", q=["¿CUÁNTAS ESTRELLAS", "TE DAN A VOS?"], options=["1 ESTRELLA", "3 ESTRELLAS", "5 ESTRELLAS"], dur=4.4),
    dict(type="outro", dur=3.0),
], title="la-hizo-una-chica-de-14", audio="musica")
if __name__ == "__main__": main(ep)
