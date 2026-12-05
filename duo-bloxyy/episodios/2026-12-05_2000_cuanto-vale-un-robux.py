"""Duo Bloxyy · 2026-12-05 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuente: Roblox Creator Hub, "Developer Exchange (DevEx)": tasa estándar 0,0038 por Robux ganado
(100.000 = US$ 380); antes del 5/9/2025 era 0,0035 (100.000 = US$ 350); mínimo 30.000 Robux ganados
(Earned Robux), 13 años o más, email verificado y cuenta DevEx. Solo cuentan Robux ganados, no comprados."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE?", lines=[("LOS ROBUX", "w"), ("SE CAMBIAN", "w"), ("POR DÓLARES", "g")],
         sizes=(150, 140, 140), icon="gift", dur=3.4),
    dict(type="trivia", q=["100.000 ROBUX", "¿CUÁNTO SON?"], options=["A) US$ 100", "B) US$ 380", "C) US$ 1.000"],
         answer=1, dur=7.0, source="Roblox Creator Hub (DevEx)"),
    dict(type="change", name="100.000 ROBUX", label="EN DÓLARES (DEVEX)", before="US$ 350", after="US$ 380", up=True,
         note="subió el 5 de septiembre de 2025", source="Roblox Creator Hub (DevEx)", dur=4.2),
    dict(type="list", title="PARA COBRAR", items=["13 AÑOS O MÁS", "30.000 ROBUX", "GANADOS CREANDO"],
         icons=["clock", "star", "cube"], step=0.7, dur=4.6, source="Roblox Creator Hub (DevEx)"),
    dict(type="hook", kicker="OJO", lines=[("LOS COMPRADOS", "w"), ("NO CUENTAN", "r")],
         sizes=(130, 160), icon="alert", dur=3.4),
    dict(type="question", q=["¿YA GANASTE", "ROBUX CREANDO?"], options=["SÍ", "TODAVÍA NO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="cuanto-vale-un-robux", audio="musica")
if __name__ == "__main__": main(ep)
