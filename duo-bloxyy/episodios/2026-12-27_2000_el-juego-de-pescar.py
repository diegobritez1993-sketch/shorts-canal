"""Duo Bloxyy · 2026-12-27 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuente: Roblox Wiki (Fandom) "Fisching/Fisch": Fisch, creado por WoozyNate, salió el 5/10/2024; llegó a mil millones de
visitas durante el evento Winter Spotlight (17/12/2024 al 2/1/2025); 1 millón de jugadores a la vez el 4/10/2025
(el juego número 14 en lograrlo); para pescar mantenés clic y soltás para tirar el anzuelo; cuando pica, un minijuego:
mantener una barra dentro de un rectángulo blanco que se mueve hasta llenar el progreso; los peces tienen pesos variables
y una chance chica de mutación (más valor y otro aspecto); con barcos vas a otras islas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("UN JUEGO", "w"), ("DE PESCAR", "y"), ("LLEGÓ A", "w"), ("1 MILLÓN", "g")],
         sizes=(130, 180, 120, 190), icon="trophy", dur=3.6),
    dict(type="hook", kicker="5 DE OCTUBRE DE 2024", lines=[("SE LLAMA", "w"), ("FISCH", "y")],
         sizes=(130, 240), icon="star", dur=3.8, source="Roblox Wiki (Fandom) · Fisch"),
    dict(type="trivia", q=["¿CÓMO SACÁS", "EL PEZ?"], options=["A) CLIC RÁPIDO", "B) CON UNA BARRA", "C) ESPERANDO"],
         answer=1, dur=7.0, source="Roblox Wiki (Fandom) · Fisch"),
    dict(type="list", title="TE PUEDE TOCAR", items=["UN PEZ GIGANTE", "UNA MUTACIÓN", "OTRA ISLA"],
         icons=["up", "star", "gift"], step=0.9, dur=4.4, source="Roblox Wiki (Fandom) · Fisch"),
    dict(type="stat", value=1000000, label="JUGADORES A LA VEZ", sub="4 de octubre de 2025, casi a su año", dur=4.2,
         source="Roblox Wiki (Fandom) · Fisch"),
    dict(type="question", q=["¿PESCARÍAS", "UNA HORA?"], options=["SÍ", "NO", "YA LO HAGO"], dur=3.8),
    dict(type="outro", dur=3.0),
], title="el-juego-de-pescar", audio="musica")
if __name__ == "__main__": main(ep)
