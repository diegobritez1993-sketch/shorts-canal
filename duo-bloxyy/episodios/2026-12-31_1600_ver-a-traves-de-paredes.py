"""Duo Bloxyy · 2026-12-31 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub "Highlighting objects" (create.roblox.com/docs/effects/highlighting): en el Explorer, ⊕ sobre
un Model o BasePart → Highlight; por defecto borde blanco y relleno rojo; OutlineColor / FillColor; FillTransparency y
OutlineTransparency de 0 (opaco, por defecto) a 1 (invisible); DepthMode AlwaysOnTop = se ve aunque haya objetos en el
medio, Occluded = se tapa; máximo 255 Highlights a la vez en el cliente, los demás se ignoran en silencio (un Highlight
desactivado también ocupa lugar)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("VER COSAS", "w"), ("A TRAVÉS DE", "w"), ("PAREDES", "y")],
         sizes=(150, 140, 200), icon="star", dur=3.6),
    dict(type="list", title="CÓMO SE HACE", items=["+ EN LA PIEZA", "HIGHLIGHT", "ELEGÍ COLORES"],
         icons=["cube", "star", "check"], step=0.9, dur=4.4, source="Roblox Creator Hub · Highlighting objects"),
    dict(type="hook", kicker="VIENE ASÍ", lines=[("BORDE BLANCO", "w"), ("RELLENO ROJO", "r")],
         sizes=(130, 130), icon="check", dur=3.8, source="Roblox Creator Hub · Highlighting objects"),
    dict(type="versus", title="¿SE VE TRAS PAREDES?", left=("OCCLUDED", "NO"), right=("ALWAYSONTOP", "SÍ"),
         dur=4.4, source="Roblox Creator Hub · Highlighting objects"),
    dict(type="hook", kicker="EL TRUCO", lines=[("FILLTRANSPARENCY", "w"), ("1 = SOLO BORDE", "y")],
         sizes=(100, 140), icon="up", dur=3.8, source="Roblox Creator Hub · Highlighting objects"),
    dict(type="stat", value=255, label="HIGHLIGHTS A LA VEZ", sub="si pasás el límite, los demás no se ven", dur=4.2,
         source="Roblox Creator Hub · Highlighting objects"),
    dict(type="outro", dur=3.0),
], title="ver-a-traves-de-paredes", audio="asmr")
if __name__ == "__main__": main(ep)
