"""Duo Bloxyy · 2027-01-02 16:00 · Secretos (Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub "In-experience leaderboards" (create.roblox.com/docs/players/leaderboards): la tabla aparece
en la lista de jugadores; hay que crear una carpeta (Folder) llamada "leaderstats", toda en minúscula, dentro de cada
jugador (Script en ServerScriptService con Players.PlayerAdded): "Roblox no agrega al jugador a la tabla si la llamás de
otra forma"; adentro van objetos de valor IntValue, NumberValue o StringValue (se cambian con .Value); orden de columnas:
el orden en que los agregás, o un BoolValue "IsPrimary" = true para ponerla primera."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="ROBLOX STUDIO", lines=[("HACÉ TU", "w"), ("TABLA DE", "w"), ("PUNTOS", "y")],
         sizes=(150, 150, 200), icon="trophy", dur=3.6),
    dict(type="list", title="3 PASOS", items=["SCRIPT EN EL SERVIDOR", "CARPETA: leaderstats", "ADENTRO: IntValue"],
         icons=["star", "cube", "check"], step=0.8, dur=4.6, source="Roblox Creator Hub · Leaderboards"),
    dict(type="alert", lines=[("TODO EN", "w"), ("MINÚSCULA", "r")], sizes=(130, 150),
         sub="si no, la tabla no aparece", dur=4.0, source="Roblox Creator Hub · Leaderboards"),
    dict(type="versus", title="¿QUÉ GUARDÁS?", left=("IntValue", "123"), right=("StringValue", "TEXTO"),
         dur=4.2, source="Roblox Creator Hub · Leaderboards"),
    dict(type="hook", kicker="DÓNDE SE VE", lines=[("ARRIBA A LA", "w"), ("DERECHA", "y"), ("CON TU NOMBRE", "w")],
         sizes=(130, 170, 110), icon="chat", dur=4.0),
    dict(type="hook", kicker="TRUCO", lines=[("IsPrimary", "y"), ("= PRIMERA", "w"), ("COLUMNA", "w")],
         sizes=(170, 130, 130), icon="star", dur=3.8, source="Roblox Creator Hub · Leaderboards"),
    dict(type="outro", dur=3.0),
], title="tu-tabla-de-puntos", audio="asmr")
if __name__ == "__main__": main(ep)
