"""Duo Bloxyy · 2026-12-19 18:00 · Misterios y leyendas · VOZ IA + MISTERIO
Fuente: Know Your Meme "The 3AM Challenge": moda de YouTube (desde 2016, creció a principios de 2017) de hacer algo a
las 3:00 a. m. "hasta supuestamente encontrar algo paranormal"; muchos parodian programas de fantasmas; la página lo
llama "an obvious stab at clickbait". Video de Roblox: "DO NOT PLAY ROBLOX AT 3 AM ON FRIDAY 13TH" (AshDubh,
13/1/2017), más de 1,7 M de vistas.
La verdad: es una moda de videos para sumar vistas; no hay nada paranormal (el juego es igual a cualquier hora)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="LEYENDAS DE ROBLOX", lines=[("NO JUEGUES", "w"), ("ROBLOX", "w"), ("A LAS 3 AM", "r")],
         sizes=(150, 170, 170), icon="ghost", dur=3.8,
         vo="No juegues Roblox a las tres de la mañana. O eso dicen."),
    dict(type="hook", kicker="ENERO DE 2017", lines=[("UN VIDEO", "w"), ("LO HIZO", "w"), ("FAMOSO", "y")],
         sizes=(150, 150, 190), icon="star", dur=4.4, source="Know Your Meme (The 3AM Challenge)",
         vo="En enero de dos mil diecisiete, un video de YouTube lo hizo famoso."),
    dict(type="stat", value=1700000, prefix="+", label="DE VISTAS", sub="«no juegues Roblox a las 3 AM»",
         dur=4.0, source="Know Your Meme (video del 13/1/2017)",
         vo="Más de un millón setecientas mil vistas."),
    dict(type="versus", title="LA VERDAD", left=("SE DECÍA", "SUSTOS"), right=("PERO ERA", "FALSO"),
         dur=4.4, source="Know Your Meme",
         vo="La verdad: era clickbait, una moda para sumar vistas."),
    dict(type="alert", lines=[("A LAS 3 AM", "w"), ("MEJOR DORMÍ", "y")], sizes=(130, 140),
         sub="Roblox es igual a cualquier hora", dur=4.0,
         vo="Roblox es igual a cualquier hora. A las tres, mejor dormí."),
    dict(type="question", q=["¿TE CREÍSTE", "UNO DE ESOS?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Alguna vez te creíste uno de esos videos?"),
    dict(type="outro", dur=3.0),
], title="no-juegues-a-las-3-am", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
