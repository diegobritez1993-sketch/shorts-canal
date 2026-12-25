"""Duo Bloxyy · 2026-12-25 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub "Parts" (create.roblox.com/docs/parts): CanCollide controla si una pieza choca con otras;
en true es impenetrable y en false "puede atravesar cualquier cosa". Transparency va de 0 (por defecto, totalmente
visible) a 1 (totalmente transparente); muchas piezas semitransparentes pueden bajar el rendimiento.
Anchored = la pieza no se mueve por la gravedad (si se desactiva CanCollide sin anclar, la pieza se cae por el piso)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("UNA PARED", "w"), ("QUE SE", "w"), ("ATRAVIESA", "y")],
         sizes=(160, 140, 180), icon="cube", dur=3.4),
    dict(type="list", title="CÓMO SE HACE", items=["ELEGÍ LA PARED", "PROPIEDADES", "DESTILDÁ CANCOLLIDE"],
         icons=["cube", "star", "check"], step=0.8, dur=4.4, source="Roblox Creator Hub · Parts"),
    dict(type="change", name="CANCOLLIDE", label="¿CHOCA O NO?", before="TRUE: CHOCA", after="FALSE: PASÁS",
         up=True, note="la pared se ve igual, pero la cruzás", dur=4.4, source="Roblox Creator Hub · Parts"),
    dict(type="alert", lines=[("¡ANCLALA!", "y"), ("SI NO,", "w"), ("SE CAE", "r")], sizes=(150, 120, 160),
         sub="activá Anchored", dur=3.8, source="Roblox Creator Hub · Parts"),
    dict(type="change", name="TRANSPARENCY", label="BONUS: HACELA INVISIBLE", before="0 = SE VE", after="1 = NO SE VE",
         up=True, note="o 0.5 para que parezca un fantasma", dur=4.4, source="Roblox Creator Hub · Parts"),
    dict(type="hook", kicker="IDEA", lines=[("ESCONDÉ UNA", "w"), ("SALA SECRETA", "y"), ("EN TU OBBY", "w")],
         sizes=(130, 160, 130), icon="lock", dur=3.6),
    dict(type="outro", dur=3.0),
], title="la-pared-que-se-atraviesa", audio="asmr")
if __name__ == "__main__": main(ep)
