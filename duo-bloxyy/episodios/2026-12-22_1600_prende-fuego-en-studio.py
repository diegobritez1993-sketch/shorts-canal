"""Duo Bloxyy · 2026-12-22 16:00 · Secretos (Studio) · VOZ IA + ASMR
Fuentes: Roblox Creator Hub, referencia de la clase Fire (create.roblox.com/docs/reference/engine/classes/Fire):
emisor de partículas prearmado para un efecto rápido de fuego; funciona dentro de una pieza (BasePart) o Attachment;
Size de 2 a 30; Heat de -25 a 25 (positivo sube, negativo baja); TimeScale 0 a 1 (0 congela); no emite luz: se
recomienda sumar una PointLight naranja. Para efectos más detallados: ParticleEmitter."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("PRENDÉ FUEGO", "y"), ("CUALQUIER", "w"), ("PIEZA", "w")],
         sizes=(170, 150, 200), icon="alert", dur=3.4,
         vo="Podés prender fuego cualquier pieza de tu juego."),
    dict(type="list", title="ASÍ DE FÁCIL", items=["ELEGÍ UNA PIEZA", "TOCÁ EL + EN EXPLORER", "BUSCÁ «FIRE»"],
         icons=["cube", "check", "star"], step=0.9, dur=4.6, source="Roblox Creator Hub (Fire)",
         vo="Elegí una pieza, tocá el más en el Explorer y buscá Fair."),
    dict(type="change", name="SIZE (TAMAÑO)", label="DE 2 A 30", before="FOGATA", after="INCENDIO", up=True,
         note="subí el número y crece la llama", dur=4.2, source="Roblox Creator Hub (Fire)",
         vo="Con Size lo hacés chiquito o gigante, hasta treinta."),
    dict(type="hook", kicker="TRUCO RARO", lines=[("HEAT EN", "w"), ("NEGATIVO", "r"), ("= FUEGO AL REVÉS", "y")],
         sizes=(140, 180, 110), icon="down", dur=4.2, source="Roblox Creator Hub (Fire): Heat de -25 a 25",
         vo="Y si ponés Jit en negativo, el fuego va para abajo."),
    dict(type="hook", kicker="TIMESCALE EN 0", lines=[("FUEGO", "y"), ("CONGELADO", "w")],
         sizes=(220, 170), icon="clock", dur=3.8, source="Roblox Creator Hub (Fire)",
         vo="Con Taim Scale en cero, queda congelado."),
    dict(type="alert", lines=[("NO ILUMINA", "w"), ("SOLO", "y")], sizes=(140, 140), sub="sumale una PointLight naranja",
         dur=3.8, source="Roblox Creator Hub (Fire)",
         vo="Ojo: no ilumina solo. Sumale una luz naranja."),
    dict(type="outro", dur=3.0),
], title="prende-fuego-en-studio", audio="asmr")
if __name__ == "__main__": main(ep)
