"""Duo Bloxyy · 2026-12-01 18:00 · Misterios y leyendas · VOZ IA + MISTERIO
Fuente: Sportskeeda "8 scariest Roblox myths & legends": The Eyeless Man ("El hombre sin ojos") apareció por primera vez
en 2008; según la historia, deja a los jugadores sin ver (con un script) y les pide que repitan una frase.
Sportskeeda define los "myths" como "Roblox accounts or connected series of accounts that exist to tell a story"
(cuentas creadas para contar una historia). Se cuenta como LEYENDA de la comunidad, con la verdad al final."""
from _base import *
ep = Episode([
    dict(type="alert", lines=[("EL HOMBRE", "w"), ("SIN OJOS", "r")], sizes=(140, 160), sub="¿EXISTE?", dur=3.6,
         vo="¿Existe el hombre sin ojos en Roblox?"),
    dict(type="hook", kicker="LA LEYENDA DICE", lines=[("APARECIÓ", "w"), ("POR PRIMERA VEZ", "w"), ("EN 2008", "y")],
         sizes=(130, 110, 170), icon="ghost", dur=4.2, source="Sportskeeda",
         vo="La leyenda dice que apareció por primera vez en dos mil ocho."),
    dict(type="list", title="EL RUMOR", items=["TU PANTALLA", "SE OSCURECE", "TE PIDE", "REPETIR UNA FRASE"],
         icons=["alert", "ghost", "chat", "question"], step=0.6, dur=5.0, source="Sportskeeda",
         vo="Dicen que te deja la pantalla a oscuras... y te pide repetir una frase."),
    dict(type="hook", kicker="LA VERDAD", lines=[("ES UN MYTH:", "w"), ("UNA HISTORIA", "y"), ("DE JUGADORES", "y")],
         sizes=(130, 150, 140), icon="check", dur=4.6, source="Sportskeeda",
         vo="La verdad: es un mito, una historia que inventaron los jugadores."),
    dict(type="hook", kicker="TRANQUI", lines=[("ES SOLO", "w"), ("UN CUENTO", "g"), ("PARA ASUSTAR", "w")],
         sizes=(130, 160, 120), icon="star", dur=3.8,
         vo="Tranqui, solo es una historia para dar miedo."),
    dict(type="question", q=["¿TE DIO", "MIEDO?"], options=["UN POCO", "PARA NADA"], dur=4.2,
         vo="¿A vos te dio miedo? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-hombre-sin-ojos", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
