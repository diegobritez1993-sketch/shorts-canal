"""Duo Bloxyy · 2026-12-29 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub "Particle emitters" (create.roblox.com/docs/effects/particle-emitters): se inserta un
ParticleEmitter en una pieza (o en un Attachment) y las partículas salen al azar dentro de la pieza; textura por defecto:
una chispa blanca; Rate = partículas por segundo, máximo 400 por emisor (100 en celular); Lifetime = cuánto dura cada
partícula en segundos (tope 20); Speed, Color, Size, Texture; usos: fuego, humo, chispas, polvo mágico, lluvia, niebla.
Creator Hub, clase ParticleEmitter: Enabled = false deja de crear partículas (las que ya salieron terminan su vida)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("HACÉ QUE", "w"), ("TU PIEZA", "w"), ("TIRE CHISPAS", "y")],
         sizes=(140, 140, 150), icon="star", dur=3.6),
    dict(type="list", title="CÓMO SE HACE", items=["ELEGÍ UNA PIEZA", "TOCÁ EL +", "PARTICLEEMITTER"],
         icons=["cube", "star", "check"], step=0.9, dur=4.6, source="Roblox Creator Hub · Particle emitters"),
    dict(type="hook", kicker="AL INSTANTE", lines=[("SALEN", "w"), ("CHISPAS", "y"), ("BLANCAS", "w")],
         sizes=(150, 210, 150), icon="star", dur=3.6, source="Roblox Creator Hub · Particle emitters"),
    dict(type="versus", title="LOS LÍMITES", left=("POR SEGUNDO", "400"), right=("DURAN HASTA", "20 S"),
         dur=4.4, source="Roblox Creator Hub · Particle emitters"),
    dict(type="alert", lines=[("¿EN CELULAR?", "w"), ("MÁXIMO 100", "y")], sizes=(120, 150),
         sub="partículas por segundo (Rate)", dur=4.0,
         source="Roblox Creator Hub · Particle emitters"),
    dict(type="list", title="SIRVE PARA", items=["FUEGO Y HUMO", "LLUVIA", "POLVO MÁGICO"],
         icons=["alert", "clock", "star"], step=0.85, dur=4.2, source="Roblox Creator Hub · Particle emitters"),
    dict(type="outro", dur=3.0),
], title="una-pieza-que-tira-chispas", audio="asmr")
if __name__ == "__main__": main(ep)
