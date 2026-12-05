"""Duo Bloxyy · 2026-12-05 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub, "Templates" (create.roblox.com/docs/resources/templates): 23 plantillas
(Platformer, Laser Tag, FPS System, Racing, Classic Obby, Capture the Flag, Team/FFA Arena, Combat, Concert,
Modern City, Castle, Pirate Island...); son juegos "uncopylocked" que se abren y editan; la mayoría aparecen en la
página de inicio de Studio. F5 = probar (Creator Hub, Studio shortcuts)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE STUDIO", lines=[("NO EMPIECES", "w"), ("DE CERO", "y")],
         sizes=(150, 180), icon="cube", dur=3.4),
    dict(type="stat", title="ROBLOX STUDIO TRAE", value=23, label="PLANTILLAS", sub="juegos armados para abrir y editar",
         source="Roblox Creator Hub, Templates", dur=4.0),
    dict(type="list", title="ALGUNAS", items=["LASER TAG", "CARRERAS", "OBBY CLÁSICO", "CAPTURA LA BANDERA"],
         icons=["star", "trophy", "cube", "check"], step=0.6, dur=4.8, source="Roblox Creator Hub, Templates"),
    dict(type="hook", kicker="CÓMO SE USA", lines=[("ABRÍ STUDIO", "w"), ("Y ELEGILA", "y"), ("AL INICIO", "w")],
         sizes=(140, 150, 140), icon="check", dur=4.0, source="Creator Hub: están en la página de inicio de Studio"),
    dict(type="hook", kicker="TRUCO", lines=[("CAMBIALE TODO", "w"), ("Y HACELO", "w"), ("TUYO", "g")],
         sizes=(130, 130, 200), icon="star", dur=3.8),
    dict(type="question", q=["¿QUÉ JUEGO", "HARÍAS VOS?"], options=["OBBY", "CARRERAS", "LASER TAG"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="plantillas-secretas-de-studio", audio="asmr")
if __name__ == "__main__": main(ep)
