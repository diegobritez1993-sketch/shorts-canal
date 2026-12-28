"""Duo Bloxyy · 2026-12-28 16:00 · Secretos (Studio) · VOZ IA + ASMR
Fuentes: Roblox Creator Hub, clase Seat (create.roblox.com/docs/reference/engine/classes/Seat): cuando un personaje
(Humanoid) toca el asiento se crea una soldadura "SeatWeld" y se sienta con la animación por defecto; Disabled = true
hace que actúe como una pieza normal; "When a player jumps, they are removed from the seat"; Occupant guarda quién
está sentado. Clase VehicleSeat: "A seat object that can be used to control a vehicle" (Throttle/Steer, MaxSpeed,
Torque, TurnSpeed, HeadsUpDisplay)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("UNA SILLA", "w"), ("DONDE TE", "w"), ("SENTÁS", "y")],
         sizes=(140, 130, 210), icon="cube", dur=3.6,
         vo="¿Querés una silla de verdad en tu juego? Mirá."),
    dict(type="list", title="CÓMO SE HACE", items=["TOCÁ EL +", "BUSCÁ «SEAT»", "LA TOCÁS: TE SENTÁS"],
         icons=["star", "question", "check"], step=0.9, dur=4.6, source="Roblox Creator Hub · Seat",
         vo="Tocá el más, buscá Sit, y cuando la tocás, te sentás solo."),
    dict(type="versus", title="DOS ASIENTOS", left=("SEAT", "SILLA"), right=("VEHICLESEAT", "AUTO"),
         dur=4.4, source="Roblox Creator Hub · Seat / VehicleSeat",
         vo="Sit es para sentarte. Víjicol Sit, para manejar un vehículo."),
    dict(type="alert", lines=[("¿NO QUERÉS", "w"), ("QUE SE SIENTEN?", "y")], sizes=(120, 110),
         sub="DISABLED = PIEZA NORMAL", dur=4.4, source="Roblox Creator Hub · Seat",
         vo="¿No querés que se sienten? Activá Diséibol y queda como una pieza normal."),
    dict(type="hook", kicker="PARA LEVANTARTE", lines=[("SALTÁ", "y"), ("Y LISTO", "w")],
         sizes=(230, 150), icon="up", dur=3.4, source="Roblox Creator Hub · Seat",
         vo="Para levantarte, saltá. Y listo."),
    dict(type="question", q=["¿QUÉ ASIENTO", "PONDRÍAS?"], options=["UN SILLÓN", "UN AUTO", "UN TRONO"], dur=3.8,
         vo="¿Qué asiento pondrías en tu juego? Comentá."),
    dict(type="outro", dur=3.0),
], title="una-silla-de-verdad", audio="asmr")
if __name__ == "__main__": main(ep)
