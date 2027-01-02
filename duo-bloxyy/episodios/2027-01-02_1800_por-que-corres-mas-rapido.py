"""Duo Bloxyy · 2027-01-02 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuente: Roblox DevForum "Beginner's guide to Humanoids" (ArtFoundation, 9/6/2020): el Humanoid es lo que mueve a tu
personaje; "la vida máxima por defecto es 100 y la WalkSpeed por defecto es 16", medida en studs por segundo;
JumpPower por defecto 50. Son propiedades del personaje que el creador del juego puede cambiar (WalkSpeed, MaxHealth)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿POR QUÉ", "w"), ("CORRÉS MÁS", "w"), ("RÁPIDO ACÁ?", "y")],
         sizes=(150, 150, 150), icon="question", dur=3.6,
         vo="¿Por qué en algunos juegos corrés más rápido?"),
    dict(type="trivia", q=["¿QUIÉN DECIDE", "TU VELOCIDAD?"], options=["A) TU INTERNET", "B) EL CREADOR", "C) TU COMPU"],
         answer=1, dur=7.0, source="Roblox DevForum · Beginner's guide to Humanoids",
         vo="¿Quién decide tu velocidad? La respuesta es: el creador."),
    dict(type="stat", value=16, label="STUDS POR SEGUNDO", sub="velocidad normal (WalkSpeed)", dur=4.2,
         source="Roblox DevForum (9/6/2020)",
         vo="La velocidad normal es dieciséis studs por segundo."),
    dict(type="versus", title="POR DEFECTO", left=("VELOCIDAD", "16"), right=("VIDA", "100"), dur=4.2,
         source="Roblox DevForum (9/6/2020)",
         vo="Y la vida arranca en cien. Pero cada juego los cambia."),
    dict(type="hook", kicker="LA VERDAD", lines=[("NO ES LAG", "w"), ("NI MAGIA", "w"), ("ES EL JUEGO", "y")],
         sizes=(140, 140, 150), icon="check", dur=3.8,
         vo="No es lag ni magia. Es el juego."),
    dict(type="question", q=["¿PREFERÍS", "JUEGOS..."], options=["RÁPIDOS", "LENTOS"], dur=3.6,
         vo="¿Preferís juegos rápidos o lentos?"),
    dict(type="outro", dur=3.0),
], title="por-que-corres-mas-rapido", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
