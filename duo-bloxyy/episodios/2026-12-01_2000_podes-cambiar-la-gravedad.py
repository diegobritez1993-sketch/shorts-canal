"""Duo Bloxyy · 2026-12-01 20:00 · Secretos (Roblox Studio) · SOLO TEXTO + MÚSICA
Fuentes: Roblox Creator Hub "Units" (create.roblox.com/docs/physics/units): 1 stud = 28 cm; gravedad "Roblox default
196.2 studs/s² | 54.936 m/s²" vs "Realistic (real-world) 35 studs/s² | 9.8 m/s²".
Creator Hub "Workspace.Gravity": la gravedad es la propiedad Gravity de Workspace (ejemplo de código con
DEFAULT_GRAVITY = 196.2 y gravedad lunar). 54,936 / 9,8 ≈ 5,6 (cuenta propia)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE STUDIO", lines=[("EN TU JUEGO", "w"), ("PODÉS CAMBIAR", "w"), ("LA GRAVEDAD", "y")],
         sizes=(120, 120, 150), icon="cube", dur=3.6),
    dict(type="hook", kicker="1 STUD MIDE", lines=[("28", "y"), ("CENTÍMETROS", "w")],
         sizes=(260, 120), icon="star", dur=3.8, source="Roblox Creator Hub"),
    dict(type="change", name="LA GRAVEDAD", label="EN STUDS POR SEGUNDO²", before="REAL: 35", after="ROBLOX: 196,2", up=True,
         note="viene así por defecto en Studio", source="Roblox Creator Hub \"Units\"", dur=4.6),
    dict(type="hook", kicker="O SEA", lines=[("CASI 6 VECES", "y"), ("MÁS FUERTE", "w"), ("QUE LA REAL", "w")],
         sizes=(150, 130, 120), icon="up", dur=4.0, source="Roblox Creator Hub (54,9 vs 9,8 m/s²)"),
    dict(type="list", title="CÓMO CAMBIARLA", items=["ABRÍ STUDIO", "ELEGÍ WORKSPACE", "BUSCÁ GRAVITY", "PROBÁ 35 O MENOS"],
         icons=["cube", "check", "question", "star"], step=0.55, dur=4.8, source="Roblox Creator Hub \"Workspace.Gravity\""),
    dict(type="hook", kicker="EL TRUCO", lines=[("CON POCA", "w"), ("GRAVEDAD", "w"), ("SALTÁS COMO", "w"), ("EN LA LUNA", "y")],
         sizes=(110, 110, 110, 140), icon="star", dur=4.0),
    dict(type="outro", dur=3.0),
], title="podes-cambiar-la-gravedad", audio="musica")
if __name__ == "__main__": main(ep)
