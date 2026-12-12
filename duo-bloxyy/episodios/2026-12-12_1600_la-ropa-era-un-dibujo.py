"""Duo Bloxyy · 2026-12-12 16:00 · Historia · VOZ IA + ASMR
Fuente: Roblox Newsroom (4/4/2022) "Layers of Genius Behind Layered Clothing": la ropa en capas (3D) se lanzó
formalmente ese día (prueba limitada desde oct. 2021); la ropa clásica es 2D; la ropa en capas se adapta a cualquier
tipo de cuerpo de avatar, "desde un Classic Blocky hasta un T-Rex"; hasta 6 capas, encima de la ropa clásica;
en los primeros 5 días de la prueba, 14,4 M de usuarios se llevaron 74,4 M de camperas gratis."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("TU ROPA", "w"), ("ANTES ERA", "w"), ("UN DIBUJO", "y")],
         sizes=(160, 140, 170), icon="question", dur=3.6,
         vo="¿Sabías que antes la ropa de tu avatar era solo un dibujo pegado?"),
    dict(type="versus", title="LA ROPA DE ROBLOX", left=("CLÁSICA", "2D"), right=("DESDE 2022", "3D"),
         source="Roblox Newsroom, 4/4/2022", dur=4.6,
         vo="La ropa clásica es plana. En abril de dos mil veintidós llegó la ropa en tres D."),
    dict(type="list", title="LA ROPA 3D", items=["SE ADAPTA A TU CUERPO", "HASTA 6 CAPAS", "VA ENCIMA DE LA CLÁSICA"],
         icons=["check", "star", "up"], step=0.7, dur=4.6, source="Roblox Newsroom, 4/4/2022",
         vo="Se estira para cualquier cuerpo, y te podés poner hasta seis capas."),
    dict(type="stat", title="EN 5 DÍAS", value=74, suffix=" M", label="CAMPERAS GRATIS", sub="se llevaron en la prueba",
         source="Roblox Newsroom, 4/4/2022", dur=4.4,
         vo="En la prueba regalaron una campera, y en cinco días se llevaron más de setenta y cuatro millones."),
    dict(type="hook", kicker="SE ADAPTA A TODO", lines=[("¡HASTA A", "w"), ("UN T-REX!", "y")], sizes=(150, 180),
         icon="cube", dur=4.0, source="Roblox Newsroom, 4/4/2022",
         vo="Y le queda bien a todos, desde el avatar de bloques hasta un tiranosaurio."),
    dict(type="question", q=["¿CLÁSICA", "O 3D?"], options=["CLÁSICA", "3D"], dur=4.0,
         vo="¿Y vos, qué ropa usás más? Comentá."),
    dict(type="outro", dur=3.0),
], title="la-ropa-era-un-dibujo", audio="asmr")
if __name__ == "__main__": main(ep)
