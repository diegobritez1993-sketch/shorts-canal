"""Duo Bloxyy · 2026-12-31 20:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Resultados de Roblox del 3er trimestre de 2026 (julio-septiembre), vía GamesBeat (29/10/2026) y Gaming Amigos
(1/11/2026): casi 34.000 millones de horas de juego ("hours engaged", -15% interanual) y 138 millones de usuarios activos
por día en promedio (DAU). Cuentas propias con esos datos: 34.000 M h ÷ 8.766 h por año ≈ 3,9 millones de años;
34.000 M h ÷ (138 M × 92 días) ≈ 2,7 h ≈ unas 2 h 40 min por día por usuario diario (promedio)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿SABÍAS QUE...?", lines=[("¿CUÁNTO", "w"), ("SE JUEGA", "w"), ("ROBLOX?", "y")],
         sizes=(160, 160, 200), icon="clock", dur=3.4),
    dict(type="stat", value=34000, suffix=" M", label="DE HORAS EN 3 MESES", sub="julio a septiembre de 2026",
         dur=4.4, source="Roblox 3er trim. 2026, vía GamesBeat (29/10/2026)"),
    dict(type="trivia", q=["¿CUÁNTOS AÑOS", "SON ESAS HORAS?"], options=["A) 3.900", "B) 390.000", "C) 3,9 MILLONES"],
         answer=2, dur=7.0, source="Cuenta: 34.000 M de horas ÷ 8.766 horas por año"),
    dict(type="stat", value=138, suffix=" M", label="JUGADORES POR DÍA", sub="promedio de julio a septiembre de 2026",
         dur=4.0, source="Roblox 3er trim. 2026, vía GamesBeat (29/10/2026)"),
    dict(type="hook", kicker="EN PROMEDIO", lines=[("UNAS", "w"), ("2 H 40 MIN", "y"), ("POR DÍA", "w")],
         sizes=(130, 190, 140), icon="clock", dur=4.0, source="Cuenta con datos de Roblox, 3er trim. 2026"),
    dict(type="question", q=["¿CUÁNTO JUGÁS", "VOS POR DÍA?"], options=["MENOS DE 1 H", "MÁS DE 2 H"], dur=3.6),
    dict(type="outro", dur=3.0),
], title="cuanto-se-juega-roblox", audio="musica")
if __name__ == "__main__": main(ep)
