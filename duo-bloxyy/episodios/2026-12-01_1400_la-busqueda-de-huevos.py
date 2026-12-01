"""Duo Bloxyy · 2026-12-01 14:00 · Historia de Roblox · VOZ IA + MÚSICA
Fuentes: Dot Esports "When was the first Roblox Egg Hunt?": "The very first Roblox Egg Hunt took place in 2008";
se hizo "through to 2020 when the last official Egg Hunt took place". RoWatcher "Roblox Seasonal Events: A Definitive
History": primer Egg Hunt oficial en 2008; el último fue "Egg Hunt 2020: Agents of E.G.G."; los huevos se coleccionaban
como accesorios para el avatar. ComicBook.com (11/6/2025): el evento "first appeared in 2008", quedó en pausa desde 2020
y volvió renovado como "The Hatch" del 2 al 12 de julio de 2025.
(Lo que pasó en 2021 no se da: las fuentes no coinciden.)"""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("EL EVENTO", "w"), ("QUE DESAPARECIÓ", "y"), ("5 AÑOS", "r")],
         sizes=(130, 120, 170), icon="gift", dur=3.6,
         vo="Este evento de Roblox desapareció cinco años."),
    dict(type="hook", kicker="DESDE 2008", lines=[("LA BÚSQUEDA", "w"), ("DE HUEVOS", "y"), ("EGG HUNT", "w")],
         sizes=(130, 160, 120), icon="star", dur=4.2, source="Dot Esports; ComicBook.com",
         vo="Era el Eg Jant, la búsqueda de huevos, desde dos mil ocho."),
    dict(type="list", title="CÓMO ERA", items=["HUEVOS ESCONDIDOS", "EN MUCHOS JUEGOS", "LOS USABAS", "EN TU AVATAR"],
         icons=["question", "cube", "gift", "trophy"], step=0.55, dur=4.6, source="RoWatcher; ComicBook.com",
         vo="Buscabas huevos escondidos en muchos juegos, y los usabas en tu avatar."),
    dict(type="hook", kicker="2020", lines=[("EL ÚLTIMO", "w"), ("OFICIAL", "y"), ("AGENTS OF E.G.G.", "w")],
         sizes=(130, 160, 96), icon="lock", dur=4.4, source="RoWatcher; Dot Esports",
         vo="El último oficial fue en dos mil veinte. Después, silencio."),
    dict(type="hook", kicker="JULIO DE 2025", lines=[("VOLVIÓ CON", "w"), ("OTRO NOMBRE:", "w"), ("THE HATCH", "y")],
         sizes=(120, 120, 170), icon="check", dur=4.4, source="ComicBook.com, 2025",
         vo="Y en julio de dos mil veinticinco volvió con otro nombre: De Jach."),
    dict(type="question", q=["¿JUGASTE ALGÚN", "EGG HUNT?"], options=["SÍ", "NUNCA"], dur=4.2,
         vo="¿Vos jugaste alguno? Contame en los comentarios."),
    dict(type="outro", dur=3.0),
], title="la-busqueda-de-huevos", audio="musica")
if __name__ == "__main__": main(ep)
