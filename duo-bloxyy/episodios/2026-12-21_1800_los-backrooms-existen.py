"""Duo Bloxyy · 2026-12-21 18:00 · Misterios y leyendas (resuelto) · VOZ IA + MISTERIO
Fuentes: Wikipedia "The Backrooms" (consultada dic. 2026): hilo anónimo de internet del 12/5/2019; la foto se tomó el
12/6/2002 en un local de Oshkosh, Wisconsin (ex mueblería) que se estaba renovando para HobbyTown; el lugar se
identificó en mayo de 2024; la sala pasó a ser una pista de autos a control remoto.
RoWatcher (ficha 3761186887, 21/12/2026): Apeirophobia, de Polaroid Studios, 2022, 441,2 M de visitas."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIOS DE ROBLOX", lines=[("¿LOS", "w"), ("BACKROOMS", "y"), ("EXISTEN?", "w")],
         sizes=(150, 180, 180), icon="question", dur=3.6,
         vo="¿Los Bacrums de Roblox existen de verdad?"),
    dict(type="stat", title="APEIROPHOBIA", value=441, suffix=" M", label="DE VISITAS", sub="Polaroid Studios, 2022", dur=4.4,
         source="RoWatcher, 21/12/2026",
         vo="En Roblox hay un juego de salas infinitas con millones de visitas."),
    dict(type="hook", kicker="LA LEYENDA · 2019", lines=[("PASILLOS", "y"), ("AMARILLOS", "y"), ("SIN SALIDA", "w")],
         sizes=(170, 170, 150), icon="ghost", dur=4.4, source="Wikipedia (The Backrooms)",
         vo="La leyenda nació en internet: pasillos amarillos sin salida, y una foto rara."),
    dict(type="hook", kicker="MAYO DE 2024", lines=[("ENCONTRARON", "w"), ("EL LUGAR", "y")], sizes=(130, 190), icon="alert",
         dur=4.0, source="Wikipedia (The Backrooms)",
         vo="Y en dos mil veinticuatro encontraron el lugar de la foto."),
    dict(type="change", name="LA VERDAD", label="LA FOTO ES DE 2002", before="¿OTRA DIMENSIÓN?", after="UNA TIENDA", up=True,
         note="en obra, en Wisconsin (EE. UU.)", dur=4.6, source="Wikipedia (The Backrooms)",
         vo="Era una tienda en obra, en Estados Unidos. Nada de otra dimensión."),
    dict(type="question", q=["¿ENTRARÍAS", "SOLO?"], options=["SÍ", "NI LOCO"], dur=3.6,
         vo="¿Vos entrarías solo? Comentá."),
    dict(type="outro", dur=3.0),
], title="los-backrooms-existen", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
