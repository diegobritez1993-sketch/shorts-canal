"""Duo Bloxyy · 2026-12-07 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub, "Terrain Editor" (create.roblox.com/docs/studio/terrain-editor): se abre desde la pestaña
Home de Studio; pestaña Create → Generate crea terreno procedural en una región; opciones Biomes, Blending, Caves,
Biome Size y Seed ("changing it generates new terrain using the same settings"); pestaña Edit para retocar
(Sculpt, Smooth, Paint, Sea Level...)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE STUDIO", lines=[("UN MUNDO", "w"), ("EN 1 CLIC", "y")],
         sizes=(170, 180), icon="cube", dur=3.4),
    dict(type="hook", kicker="EDITOR DE TERRENO", lines=[("EL BOTÓN", "w"), ("GENERATE", "g")], sizes=(150, 170),
         icon="star", dur=3.8, source="Roblox Creator Hub, Terrain Editor"),
    dict(type="list", title="VOS ELEGÍS", items=["BIOMAS", "CUEVAS", "TAMAÑO", "MEZCLA"],
         icons=["star", "cube", "check", "star"], step=0.6, dur=4.6, source="Roblox Creator Hub, Terrain Editor"),
    dict(type="hook", kicker="EL TRUCO", lines=[("CAMBIÁ LA", "w"), ("SEMILLA", "y"), ("= OTRO MUNDO", "g")],
         sizes=(140, 170, 130), icon="question", dur=4.0, source="Creator Hub: opción Seed"),
    dict(type="versus", title="DOS PESTAÑAS", left=("CREATE", "GENERAR"), right=("EDIT", "RETOCAR"), dur=4.2,
         source="Roblox Creator Hub, Terrain Editor"),
    dict(type="question", q=["¿QUÉ MUNDO", "HARÍAS?"], options=["ISLA", "MONTAÑAS", "CUEVAS"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-generador-de-mundos", audio="asmr")
if __name__ == "__main__": main(ep)
