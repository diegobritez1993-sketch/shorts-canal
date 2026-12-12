"""Duo Bloxyy · 2026-12-12 20:00 · Secretos (Studio) · VOZ IA + MÚSICA
Fuente: Roblox Creator Hub "Collaboration" (create.roblox.com/docs/projects/collaboration): botón Collaborate a la
derecha de la barra superior (activa Team Create); en juegos de un usuario el permiso Edit solo se da a amigos de Roblox;
niveles Owner, Edit, Play, No Access; cada colaborador tiene un color propio y se resaltan sus selecciones y su cursor en
el editor de scripts (Live Scripting, activado por defecto); comentarios: tecla C o botón Comment, clic en una parte."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE STUDIO", lines=[("CREÁ UN JUEGO", "w"), ("CON TU AMIGO", "y"), ("A LA VEZ", "r")],
         sizes=(120, 130, 160), icon="cube", dur=3.6,
         vo="¿Sabías que podés crear un juego con tu amigo, al mismo tiempo?"),
    dict(type="change", name="PASO 1", label="BOTÓN COLLABORATE", before="SOLO VOS", after="EN EQUIPO", up=True,
         note="arriba a la derecha", source="Roblox Creator Hub \"Collaboration\"", dur=4.2,
         vo="En Estudio, tocá el botón Colabóreit, arriba a la derecha."),
    dict(type="list", title="PERMISOS", items=["OWNER: EL DUEÑO", "EDIT: CONSTRUYE", "PLAY: SOLO JUEGA"],
         icons=["star", "check", "cube"], step=0.7, dur=4.6, source="Roblox Creator Hub",
         vo="Dale permiso de editar. Ojo: tiene que estar en tu lista de amigos."),
    dict(type="hook", kicker="EN VIVO", lines=[("CADA UNO", "w"), ("CON SU", "w"), ("COLOR", "y")],
         sizes=(150, 130, 190), icon="star", dur=4.2, source="Roblox Creator Hub",
         vo="Cada uno tiene su color, y ves en vivo lo que el otro toca y escribe."),
    dict(type="alert", lines=[("TECLA C:", "y"), ("COMENTARIOS", "w")], sizes=(150, 120),
         sub="DEJALE NOTAS EN EL MAPA", source="Roblox Creator Hub", dur=4.0,
         vo="Y con la tecla C le dejás notas en cualquier parte del mapa."),
    dict(type="question", q=["¿CON QUIÉN", "CREARÍAS?"], options=["UN AMIGO", "MI FAMILIA", "SOLO"], dur=4.2,
         vo="¿Con quién crearías tu juego? Contame abajo."),
    dict(type="outro", dur=3.0),
], title="crea-con-tu-amigo", audio="musica")
if __name__ == "__main__": main(ep)
