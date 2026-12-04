"""Duo Bloxyy · 2026-12-04 16:00 · Historia de Roblox · VOZ IA + ASMR
Fuente: Roblox Newsroom (9/4/2024) "The Hunt: First Edition: helping us plan future Roblox-wide events": arrancó el 15 de
marzo de 2024 y duró dos semanas; 100 experiencias de creadores con misiones nuevas; primer evento de toda la plataforma en
tres años; 34 millones de usuarios; 128 millones de horas; 212 millones de misiones completadas; premio por 5 misiones y el
raro "Infinite Egg" pedía al menos 95. Juegos incluidos: Doors, Arsenal, Piggy, Catalog Avatar Creator."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("EL EVENTO", "w"), ("DE 100", "y"), ("JUEGOS", "w")],
         sizes=(150, 200, 150), icon="trophy", dur=3.8,
         vo="Roblox hizo un evento en cien juegos a la vez."),
    dict(type="hook", kicker="15 DE MARZO DE 2024", lines=[("THE HUNT", "y"), ("FIRST", "w"), ("EDITION", "w")],
         sizes=(180, 140, 140), icon="star", dur=4.0, source="Roblox Newsroom, 2024",
         vo="Se llamó De Jánt, y arrancó el quince de marzo."),
    dict(type="list", title="CÓMO FUNCIONABA", items=["100 JUEGOS", "MISIONES EN CADA UNO", "PREMIOS GRATIS"],
         icons=["cube", "check", "gift"], step=0.7, dur=4.6, source="Roblox Newsroom, 2024",
         vo="Cada juego tenía misiones, y cumplirlas daba premios gratis."),
    dict(type="stat", value=34000000, label="JUGADORES", sub="en solo dos semanas", source="Roblox Newsroom, 2024", dur=4.2,
         vo="Jugaron treinta y cuatro millones de personas."),
    dict(type="stat", value=95, label="MISIONES", sub="para el Huevo Infinito, el premio más difícil",
         source="Roblox Newsroom, 2024", dur=4.6,
         vo="Y el premio más difícil, el Huevo Infinito, pedía noventa y cinco misiones."),
    dict(type="question", q=["¿JUGASTE", "THE HUNT?"], options=["SÍ", "NO"], dur=4.0,
         vo="¿Vos jugaste De Jánt? Contame en los comentarios."),
    dict(type="outro", dur=3.0),
], title="el-evento-de-100-juegos", audio="asmr")
if __name__ == "__main__": main(ep)
