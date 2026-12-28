"""Duo Bloxyy · 2026-12-28 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox Wiki (Fandom) "Hide and Seek Extreme" (Tim7775): salió el 18/1/2015; rework de juegos de escondida
más viejos; hasta 13 jugadores, ronda de 4 minutos, 60 s para esconderse antes de que se descongele el que busca;
mapas The Kitchen, The Attic, The Workshop, The Store, The Backyard, Ethan's Bedroom; los "It" tienen un poder:
Glue, Camera, Sprint o Stun. RoWatcher (consultado 27/12/2026): enero 2015, 3.400 M de visitas.
Wikipedia "List of Roblox games": basado en el juego infantil, un jugador al azar es "It" y busca a los demás."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("LA ESCONDIDA", "y"), ("EN UNA CASA", "w"), ("GIGANTE", "y")],
         sizes=(150, 120, 200), icon="question", dur=3.6,
         vo="La escondida, en una casa gigante."),
    dict(type="hook", kicker="18 DE ENERO DE 2015", lines=[("HIDE AND SEEK", "w"), ("EXTREME", "y")],
         sizes=(130, 200), icon="star", dur=4.0, source="Roblox Wiki (Fandom) · Hide and Seek Extreme",
         vo="Se llama Jaid and Sik Extrím. Salió en dos mil quince."),
    dict(type="list", title="TE ESCONDÉS EN", items=["LA COCINA", "EL ÁTICO", "EL TALLER"],
         icons=["cube", "lock", "star"], step=0.85, dur=4.4, source="Roblox Wiki (Fandom) · Hide and Seek Extreme",
         vo="Te escondés en la cocina, el ático o el taller."),
    dict(type="versus", title="CÓMO SE JUEGA", left=("ESCONDERTE", "60 S"), right=("LA RONDA", "4 MIN"),
         dur=4.6, source="Roblox Wiki (Fandom) · Hide and Seek Extreme",
         vo="Tenés sesenta segundos para esconderte. La ronda dura cuatro minutos."),
    dict(type="list", title="PODERES DEL QUE BUSCA", items=["PEGAMENTO", "CÁMARA", "CORRER RÁPIDO", "ATURDIR"],
         icons=["lock", "star", "up", "alert"], step=0.7, dur=4.8, source="Roblox Wiki (Fandom) · Hide and Seek Extreme",
         vo="El que busca tiene un poder: pegamento, cámara, correr o aturdir."),
    dict(type="question", q=["¿TE ESCONDÉS", "O BUSCÁS?"], options=["ME ESCONDO", "BUSCO"], dur=3.6,
         vo="¿Vos te escondés o buscás? Comentá."),
    dict(type="outro", dur=3.0),
], title="la-escondida-gigante", audio="musica")
if __name__ == "__main__": main(ep)
