"""Duo Bloxyy · 2026-12-15 14:00 · Secretos · VOZ IA + MÚSICA
Fuentes: Roblox DevForum "Disabling I and O keys to zoom the camera in and out" (la acción por defecto
"RbxCameraKeypress" cubre el zoom con I y O y el paneo con las flechas izquierda/derecha);
Pro Game Guides "Roblox Keybinds & Keyboard Controls" (I acercar, O alejar, rueda del mouse, clic derecho + mover para girar);
Roblox DevForum "Introducing Camera Toggle" (26/2/2020): modo de cámara "CameraToggle" en el menú del juego,
tocás el clic derecho una vez y movés la cámara sin mantener apretado ningún botón; funciona en 1ª y 3ª persona."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE ROBLOX", lines=[("MOVÉ LA", "w"), ("CÁMARA", "y"), ("SIN MOUSE", "r")],
         sizes=(140, 190, 160), icon="question", dur=3.6,
         vo="¿Sabías que podés mover la cámara sin el mouse?"),
    dict(type="list", title="SOLO CON EL TECLADO", items=["I = ACERCAR", "O = ALEJAR", "FLECHAS = GIRAR"],
         icons=["up", "down", "star"], step=0.8, dur=5.0, source="Roblox DevForum; Pro Game Guides",
         vo="Con la I acercás, con la O alejás, y con las flechas girás."),
    dict(type="alert", lines=[("¿SE TE CANSA", "w"), ("EL DEDO?", "r")], sizes=(120, 160),
         sub="MANTENER EL CLIC DERECHO CANSA", dur=3.6,
         vo="¿Te cansa mantener apretado el clic derecho?"),
    dict(type="change", name="CAMERA TOGGLE", label="MENÚ: MODO DE CÁMARA", before="MANTENER CLIC", after="1 TOQUE", up=True,
         note="tocás clic derecho y girás sin mantenerlo", source="Roblox DevForum, 26/2/2020", dur=4.8,
         vo="Activá Cámera Tógol en el menú. Tocás el clic derecho una vez, y listo."),
    dict(type="question", q=["¿MOUSE O", "TECLADO?"], options=["MOUSE", "TECLADO"], dur=4.0,
         vo="¿Y vos, mouse o teclado? Comentá."),
    dict(type="outro", dur=3.0),
], title="la-camara-sin-mouse", audio="musica")
if __name__ == "__main__": main(ep)
