"""Duo Bloxyy · 2026-12-27 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuentes: Roblox Creator Hub "Light sources" (create.roblox.com/docs/effects/light-sources): PointLight (luz en todas
direcciones desde un punto: lámparas, antorchas), SpotLight (cono: linternas, faroles, faros) y SurfaceLight (desde una
cara de la pieza: pantallas, carteles); se insertan en una pieza (BasePart) o Attachment; se ajustan Brightness, Range,
Color y Shadows; Brightness no agranda el alcance.
Roblox DevForum "Extended Light Ranges: Doubling the Limit to 120" (Rendering Team, 23/9/2025): el límite de Range pasó
de 60 a 120 studs en PointLight, SpotLight y SurfaceLight; más alcance cuesta más rendimiento."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("HACÉ QUE", "w"), ("UNA PIEZA", "w"), ("DÉ LUZ", "y")],
         sizes=(140, 150, 210), icon="star", dur=3.4),
    dict(type="list", title="CÓMO SE HACE", items=["ELEGÍ LA PIEZA", "TOCÁ EL +", "POINTLIGHT"],
         icons=["cube", "star", "check"], step=0.8, dur=4.4, source="Roblox Creator Hub · Light sources"),
    dict(type="list", title="3 TIPOS DE LUZ", items=["POINT: ANTORCHA", "SPOT: LINTERNA", "SURFACE: PANTALLA"],
         icons=["star", "alert", "cube"], step=0.9, dur=4.6, source="Roblox Creator Hub · Light sources"),
    dict(type="versus", title="LO QUE CAMBIÁS", left=("BRIGHTNESS", "FUERZA"), right=("RANGE", "ALCANCE"),
         dur=4.2, source="Roblox Creator Hub · Light sources"),
    dict(type="change", name="RANGE MÁXIMO", label="DESDE SEPTIEMBRE 2025", before="60 STUDS", after="120 STUDS",
         up=True, note="más alcance = más trabajo para tu compu", dur=4.4, source="Roblox DevForum, 23/9/2025"),
    dict(type="hook", kicker="IDEA", lines=[("UNA CUEVA", "w"), ("OSCURA CON", "w"), ("ANTORCHAS", "y")],
         sizes=(140, 130, 170), icon="lock", dur=3.6),
    dict(type="outro", dur=3.0),
], title="una-pieza-que-da-luz", audio="asmr")
if __name__ == "__main__": main(ep)
