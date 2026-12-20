"""Duo Bloxyy · 2026-12-20 16:00 · Historia · VOZ IA + ASMR
Fuente: Roblox Wiki (Fandom) "Starter place": lugares que se crean "automatically ... when a user creates their account".
2007: mapa con una casa, una plaza de juegos (playground) y bloques; fines de 2008: carteles para enseñar a construir;
19/10/2012: pasó a ser una base gris (baseplate); 2016 un lugar con edificios y árboles que a mediados de 2017 volvió
a la base gris."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("TU CUENTA", "w"), ("TRAÍA UN", "w"), ("JUEGO", "y")],
         sizes=(160, 150, 210), icon="gift", dur=3.6,
         vo="¿Sabías que tu cuenta de Roblox traía un juego de regalo?"),
    dict(type="hook", kicker="LUGAR INICIAL", lines=[("SE CREA", "w"), ("SOLO", "y")], sizes=(160, 200),
         icon="cube", dur=4.0, source="Roblox Wiki (Starter place)",
         vo="Se llama lugar inicial, y se crea solo al hacer tu cuenta."),
    dict(type="list", title="EN 2007 TRAÍA", items=["UNA CASA", "UNA PLAZA", "BLOQUES PARA JUGAR"],
         icons=["star", "star", "cube"], dur=4.6, source="Roblox Wiki (Starter place)",
         vo="En dos mil siete traía una casa, una plaza y bloques."),
    dict(type="hook", kicker="FINES DE 2008", lines=[("CARTELES", "y"), ("PARA APRENDER", "w"), ("A CONSTRUIR", "w")],
         sizes=(170, 120, 120), icon="chat", dur=4.2, source="Roblox Wiki (Starter place)",
         vo="Después sumó carteles para enseñarte a construir."),
    dict(type="change", name="EN 2012", label="19 DE OCTUBRE", before="CASA Y PLAZA", after="BASE GRIS", up=False,
         dur=4.2, source="Roblox Wiki (Starter place), 19/10/2012",
         vo="Y en dos mil doce, todo eso pasó a ser una simple base gris."),
    dict(type="question", q=["¿CONOCÍAS", "TU LUGAR?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Vos conocías tu lugar inicial? Comentá."),
    dict(type="outro", dur=3.0),
], title="tu-cuenta-traia-un-juego", audio="asmr")
if __name__ == "__main__": main(ep)
