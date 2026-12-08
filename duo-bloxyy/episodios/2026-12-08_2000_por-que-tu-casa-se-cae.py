"""Duo Bloxyy · 2026-12-08 20:00 · Secretos (Studio) · VOZ IA + MÚSICA
Fuente: Roblox Creator Hub, "Parts" (create.roblox.com/docs/parts): "You should anchor most parts in your game or gravity
and physics will affect your parts as soon as the game runs." El botón Anchor de la barra "controls whether the part will
be immovable by physics"; atajo Alt+A (Windows) / Opción+A (Mac). Anchored figura entre las propiedades comunes."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="ROBLOX STUDIO", lines=[("¿TU CASA", "w"), ("SE DESARMA", "r"), ("AL PROBAR?", "w")],
         sizes=(150, 160, 150), icon="alert", dur=3.6,
         vo="¿Tu casa se desarma cuando probás el juego?"),
    dict(type="hook", kicker="EL SECRETO", lines=[("SE LLAMA", "w"), ("ANCHORED", "y")], sizes=(150, 190),
         icon="lock", dur=3.6, source="Roblox Creator Hub, Parts",
         vo="El secreto se llama Ánkord: anclado."),
    dict(type="versus", title="ANCHORED", left=("APAGADO", "CAE"), right=("PRENDIDO", "FIJA"), dur=4.4,
         source="Creator Hub: sin anclar, la gravedad la mueve",
         vo="Sin anclar, la gravedad la tira apenas arranca. Anclada, no se mueve."),
    dict(type="list", title="CÓMO ANCLAR", items=["ELEGÍ LAS PIEZAS", "BOTÓN ANCHOR", "O ALT + A"],
         icons=["cube", "lock", "star"], step=0.8, dur=4.8, source="Roblox Creator Hub (en Mac: Opción + A)",
         vo="Elegí las piezas y tocá el botón Ánkor, o apretá Alt más A."),
    dict(type="hook", kicker="TRUCO", lines=[("DEJÁ SUELTO", "w"), ("SOLO LO QUE", "w"), ("SE TIENE QUE", "w"), ("MOVER", "g")],
         sizes=(120, 120, 120, 160), dur=4.4,
         vo="Truco: dejá suelto solo lo que tiene que moverse, como una pelota."),
    dict(type="question", q=["¿YA CREASTE", "ALGO EN STUDIO?"], options=["SÍ", "TODAVÍA NO"], dur=4.0,
         vo="¿Ya creaste algo en Estudio? Contame."),
    dict(type="outro", dur=3.0),
], title="por-que-tu-casa-se-cae", audio="musica")
if __name__ == "__main__": main(ep)
