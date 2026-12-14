"""Duo Bloxyy · 2026-12-14 18:00 · Misterios (resueltos) · SOLO TEXTO + MISTERIO
Fuentes: Roblox Newsroom 13/4/2026 "Roblox presenta las cuentas Roblox Kids y Roblox Select" (D. Baszucki):
Kids 5 a 8 años, Select 9 a 15; Kids solo juegos con etiqueta Mínima o Leve; Select hasta Moderado; Select pasa a cuenta
estándar a los 16. Roblox Newsroom 20/5/2026 "What families should know": arranque en Australia, Indonesia, Países Bajos
y Nueva Zelanda, global desde principios de junio; 16+ ve todo menos Restricted (18+); quedan afuera juegos de "juntarse
a charlar" (social hangout) y de dibujo libre; la edad sale del control de edad (estimación facial o documento)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("¿POR QUÉ", "w"), ("NO TE APARECE", "w"), ("ESE JUEGO?", "r")],
         sizes=(140, 120, 150), icon="ghost", dur=3.8),
    dict(type="alert", lines=[("TU AMIGO LO VE...", "w"), ("VOS NO", "r")], sizes=(110, 170),
         sub="¿HACKER? ¿ERROR?", dur=3.8),
    dict(type="list", title="LA VERDAD: 3 CUENTAS", items=["KIDS: 5 A 8 AÑOS", "SELECT: 9 A 15", "ROBLOX: 16+"],
         icons=["lock", "lock", "check"], step=0.7, dur=4.8, source="Roblox Newsroom, 13/4/2026"),
    dict(type="list", title="QUÉ JUEGOS VE CADA UNA", items=["KIDS: MÍNIMO Y LEVE", "SELECT: + MODERADO", "18+: RESTRINGIDO"],
         icons=["star", "star", "lock"], step=0.7, dur=4.8, source="Roblox Newsroom, 20/5/2026"),
    dict(type="hook", kicker="DESDE JUNIO 2026", lines=[("NO ES BUG:", "w"), ("DEPENDE", "y"), ("DE TU EDAD", "y")],
         sizes=(130, 160, 150), icon="lock", dur=4.0, source="Roblox Newsroom, 2026"),
    dict(type="question", q=["¿TE PASÓ", "CON UN JUEGO?"], options=["SÍ", "NO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="los-juegos-que-no-te-aparecen", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
