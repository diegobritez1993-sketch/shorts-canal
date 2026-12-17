"""Duo Bloxyy · 2026-12-17 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Distractify (B. Vincent, 22/10/2020, act. 29/4/2021): Royale High debutó en 2017 con el nombre
"Fairies and Mermaids Winx High School". RoWatcher News (13/1/2026): creado por callmehbob, publicado el 10/4/2017 como
fan game no oficial de Winx; después renombrado Royale High; en clases ganás diamantes y experiencia (XP).
RoTrends (ficha del juego, dic. 2026): creado el 10/4/2017 por callmehbob, ~10.500 M de visitas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ROYALE HIGH", "y"), ("NO SE LLAMABA", "w"), ("ASÍ", "r")],
         sizes=(150, 120, 200), icon="question", dur=3.4,
         vo="Royale High no se llamaba así."),
    dict(type="trivia", q=["¿CÓMO SE", "LLAMABA?"], options=["A) PRINCESS CASTLE", "B) WINX HIGH SCHOOL", "C) ROYAL ACADEMY"],
         answer=1, dur=7.0, source="Distractify (2020)",
         vo="¿Cómo se llamaba al principio? Pensalo."),
    dict(type="change", name="ABRIL 2017", label="EL NOMBRE ORIGINAL", before="WINX HIGH", after="ROYALE HIGH",
         note="era un juego de fans de la serie Winx", dur=4.8, source="RoWatcher (2026); RoTrends",
         vo="Salió en abril de dos mil diecisiete como Uinx Jai Scul, un juego de fans."),
    dict(type="stat", value=10500, prefix="+", suffix=" M", label="DE VISITAS", sub="lo creó callmehbob",
         dur=4.0, source="RoTrends, dic. 2026",
         vo="Hoy tiene más de diez mil millones de visitas."),
    dict(type="list", title="QUÉ HACÉS AHÍ", items=["IR A CLASES", "GANAR DIAMANTES", "SUBIR DE NIVEL"],
         icons=["check", "star", "up"], step=0.8, dur=4.2, source="RoWatcher (2026)",
         vo="Vas a clases, ganás diamantes y subís de nivel."),
    dict(type="question", q=["¿JUGASTE", "ROYALE HIGH?"], options=["SÍ", "NO"], dur=3.4,
         vo="¿Lo jugaste? Comentá."),
    dict(type="outro", dur=3.0),
], title="royale-high-era-otro-juego", audio="musica")
if __name__ == "__main__": main(ep)
