"""Duo Bloxyy · 2026-12-26 16:00 · Secretos (Studio) · VOZ IA + ASMR
Fuente: Roblox Creator Hub, tutorial "Deadly lava" (create.roblox.com/docs/tutorials/use-case-tutorials/scripting/
basic-scripting/deadly-lava): insertar una Part, llamarla LavaFloor, Material = Neon y Color naranja para que parezca
lava; meterle un Script llamado Kill. El script conecta el evento Touched de la pieza, busca un Humanoid en el padre de
lo que la tocó (FindFirstChild("Humanoid")) y si lo encuentra pone humanoid.Health = 0. Reaparecés en el inicio."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("HACÉ UN PISO", "w"), ("DE LAVA", "r"), ("DE VERDAD", "y")],
         sizes=(140, 200, 150), icon="alert", dur=3.6,
         vo="¿Querés un piso de lava de verdad en tu obby?"),
    dict(type="list", title="PASO 1", items=["INSERTÁ UNA PIEZA", "LLAMALA LAVAFLOOR", "COLOR NARANJA"],
         icons=["cube", "star", "check"], step=0.9, dur=4.4, source="Roblox Creator Hub · Deadly lava",
         vo="Insertá una pieza, llamala Lava Flor y pintala de naranja."),
    dict(type="change", name="MATERIAL", label="QUE BRILLE", before="PLASTIC", after="NEON",
         up=True, note="así parece lava", dur=4.0, source="Roblox Creator Hub · Deadly lava",
         vo="Cambiá el material a neón. Así brilla como lava."),
    dict(type="hook", kicker="PASO 2 · SCRIPT", lines=[("SI TE TOCA", "w"), ("UN JUGADOR...", "y"), ("HEALTH = 0", "r")],
         sizes=(130, 140, 170), icon="cube", dur=4.6, source="Roblox Creator Hub · Deadly lava",
         vo="Adentro, un script: si la toca un jugador, su vida pasa a cero."),
    dict(type="alert", lines=[("TOCÁS", "w"), ("LA LAVA...", "y"), ("¡AL INICIO!", "r")], sizes=(140, 150, 160),
         sub="evento Touched + Humanoid", dur=4.0, source="Roblox Creator Hub · Deadly lava",
         vo="La tocás, y volvés al inicio. Como en los obbys."),
    dict(type="question", q=["¿QUÉ TRAMPA", "LE PONDRÍAS?"], options=["LAVA", "PINCHOS", "OTRA"], dur=3.8,
         vo="¿Qué trampa le pondrías a tu obby? Comentá."),
    dict(type="outro", dur=3.0),
], title="el-piso-de-lava", audio="asmr")
if __name__ == "__main__": main(ep)
