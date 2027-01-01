"""Duo Bloxyy · 2027-01-01 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox DevForum "Announcing Unlocked Avatar Scaling: Expanding the Roblox Universe" (15/10/2018): Rthro llega
primero a desarrolladores; los jugadores podrán escalar hasta el 100% en los días siguientes; paquetes (bundles) para
Rthro, incluidos paquetes gratis; panel en Studio para que el creador elija cuánto escalado se permite ("Classic Roblox",
"Full Rthro", "Full Player Choice"); "No vamos a quitar R6 ni los R15 actuales".
Roblox Wiki (Fandom) "R15": 22/10/2018 Body Type desbloqueado al 100% (antes tope 30%).
Roblox Wiki (Fandom) "Body scaling": Body Type es la base del escalado de Rthro (entonces llamado "Anthro"),
hace que el avatar se vea más alto y delgado."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("¿DE DÓNDE", "w"), ("SALIÓ EL", "w"), ("AVATAR ALTO?", "y")],
         sizes=(150, 150, 160), icon="question", dur=3.6,
         vo="¿De dónde salió el avatar alto y flaquito?"),
    dict(type="hook", kicker="SE LLAMA", lines=[("RTHRO", "y"), ("ANTES: ANTHRO", "w")],
         sizes=(220, 110), icon="star", dur=3.8, source="Roblox Wiki (Fandom) · Body scaling",
         vo="Se llama Arzro. Antes le decían Ánzro."),
    dict(type="change", name="BODY TYPE", label="TOPE DEL DESLIZADOR", before="30%", after="100%", up=True,
         note="22 de octubre de 2018", dur=4.4, source="Roblox Wiki (Fandom) · R15",
         vo="En octubre de dos mil dieciocho, el deslizador pasó de treinta a cien por ciento."),
    dict(type="list", title="LO QUE TRAJO", items=["MÁS ALTO Y FLACO", "PAQUETES GRATIS", "EL CREADOR ELIGE"],
         icons=["up", "gift", "check"], step=0.9, dur=4.6, source="Roblox DevForum (15/10/2018)",
         vo="Avatares más altos, paquetes gratis, y cada creador elige cuánto se estira."),
    dict(type="hook", kicker="TRANQUI", lines=[("R6 Y R15", "y"), ("NO SE FUERON", "w")],
         sizes=(170, 130), icon="check", dur=3.6, source="Roblox DevForum (15/10/2018)",
         vo="Y tranqui: erre seis y erre quince no se fueron."),
    dict(type="question", q=["¿QUÉ USÁS", "VOS?"], options=["CLÁSICO", "RTHRO"], dur=3.6,
         vo="¿Vos qué usás, clásico o Arzro?"),
    dict(type="outro", dur=3.0),
], title="el-avatar-alto", audio="musica")
if __name__ == "__main__": main(ep)
