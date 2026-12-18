"""Duo Bloxyy · 2026-12-18 16:00 · Historia · VOZ IA + ASMR
Fuentes: Creative Bloq "The Roblox logo: a history": el logo de 2006 salió de un boceto del ilustrador Mike Rayhawk que
él llamó "throwaway" (descartable) y se usó casi igual hasta 2017; en 2017 rebrand con Gill Sans Ultra Bold, sin la
rayita (macron) y con la primera "o" girada; en 2018 se fue el rojo (versión monocromática); en 2022 Gotham, letras más
finas y la segunda "o" redonda. Roblox Newsroom "Our refreshed logo" (ago. 2022). Roblox Wiki (Fandom) "History of
the Roblox logo": más de 10 versiones, actual desde el 29/8/2022.
(No se dibuja ningún logo: solo texto.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("EL LOGO", "w"), ("ERA UN DIBUJO", "w"), ("DESCARTABLE", "y")],
         sizes=(170, 120, 150), icon="question", dur=3.8,
         vo="El logo de Roblox salió de un dibujo descartable."),
    dict(type="hook", kicker="2006", lines=[("UN BOCETO", "w"), ("«PARA TIRAR»", "y")], sizes=(150, 150), icon="star",
         dur=4.4, source="Creative Bloq (Mike Rayhawk)",
         vo="En dos mil seis, un ilustrador hizo un boceto rápido, para tirar. Y quedó."),
    dict(type="change", name="2017", label="LETRA NUEVA", before="O DERECHA", after="O GIRADA", up=True,
         dur=4.2, source="Creative Bloq",
         vo="En dos mil diecisiete llegó la letra nueva, con la o girada."),
    dict(type="change", name="2018", label="CHAU AL COLOR", before="ROJO", after="BLANCO Y NEGRO", up=False,
         dur=4.0, source="Creative Bloq",
         vo="En dos mil dieciocho se fue el rojo."),
    dict(type="change", name="2022", label="EL DE HOY", before="2 O CUADRADAS", after="1 O REDONDA", up=True,
         dur=4.4, source="Roblox Newsroom, ago. 2022",
         vo="Y en dos mil veintidós, letras más finas y la segunda o redonda."),
    dict(type="stat", value=10, prefix="+", label="VERSIONES DEL LOGO", sub="desde 2004",
         dur=4.0, source="Roblox Wiki (Fandom)",
         vo="En total, más de diez versiones. ¿Cuál te gusta más?"),
    dict(type="outro", dur=3.0),
], title="el-logo-era-un-dibujo-descartable", audio="asmr")
if __name__ == "__main__": main(ep)
