"""Duo Bloxyy · 2026-12-18 20:00 · Secretos (Studio) · VOZ IA + MÚSICA
Fuentes: Roblox API Reference (robloxapi.github.io, clase SpawnLocation, documentación de Roblox): Duration = "The length
of time, in seconds, that a ForceField will be applied to a Player character spawning at this SpawnLocation", por
defecto 10 s; Neutral (def. true) = no está atado a un equipo; AllowTeamChangeOnTouch = te une al equipo al tocarlo;
"If multiple eligible spawns are available to a Player, a random one will be chosen."
Roblox Creator Hub "Spawn and respawn": el campo de fuerza se activa si Duration es mayor que 0; spawns por equipo con
TeamColor y Neutral = false."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("EL ESCUDO", "w"), ("DE 10", "y"), ("SEGUNDOS", "y")],
         sizes=(160, 210, 170), icon="lock", dur=3.6,
         vo="¿Viste el escudo que tenés al aparecer?"),
    dict(type="stat", value=10, suffix=" s", label="DE CAMPO DE FUERZA", sub="lo da el SpawnLocation",
         dur=4.4, source="Roblox API Reference (SpawnLocation.Duration)",
         vo="Lo da el Spaun Lokéishon: diez segundos de campo de fuerza."),
    dict(type="change", name="DURATION", label="LO CAMBIÁS EN PROPIEDADES", before="10", after="0 = SIN ESCUDO", up=False,
         dur=4.4, source="Roblox Creator Hub",
         vo="En Diuréishon lo cambiás. Con cero, no hay escudo."),
    dict(type="hook", kicker="¿VARIOS SPAWNS?", lines=[("TE TOCA", "w"), ("UNO AL AZAR", "y")], sizes=(150, 150),
         icon="question", dur=4.0, source="Roblox API Reference",
         vo="Si ponés varios, Roblox elige uno al azar."),
    dict(type="list", title="MÁS TRUCOS", items=["TEAMCOLOR: SPAWN POR EQUIPO", "NEUTRAL: PARA TODOS", "TOCARLO TE CAMBIA DE EQUIPO"],
         icon="check", dur=5.0, source="Roblox API Reference; Creator Hub",
         vo="Con Tim Cólor hacés un spawn por equipo, y hasta podés cambiar de equipo al tocarlo."),
    dict(type="question", q=["¿CON ESCUDO", "O SIN ESCUDO?"], options=["10 S", "0 S"], dur=3.6,
         vo="¿Vos lo dejás con escudo o sin escudo? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-escudo-de-10-segundos", audio="musica")
if __name__ == "__main__": main(ep)
