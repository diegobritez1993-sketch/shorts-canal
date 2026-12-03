"""Duo Bloxyy · 2026-12-03 20:00 · Secretos · SOLO TEXTO + MÚSICA
Fuente: Roblox Creator Hub "Free camera mode" (create.roblox.com/docs/workspace/camera/free-camera): freecam con
Left Shift + P (solo con teclado); disponible en Studio al probar, y en el juego publicado solo si sos el dueño o tenés
permisos de edición; W A S D para volar, E/Q subir y bajar, rueda del mouse zoom, mantener Shift para ir más lento;
Ctrl + Left Shift + G esconde/muestra la interfaz principal."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE ROBLOX", lines=[("LA CÁMARA", "w"), ("SECRETA", "y"), ("DE ROBLOX", "w")],
         sizes=(150, 180, 140), icon="question", dur=3.6),
    dict(type="hook", kicker="APRETÁ", lines=[("SHIFT + P", "y"), ("Y VOLÁS", "w"), ("CON LA CÁMARA", "w")],
         sizes=(180, 140, 120), icon="star", dur=4.0, source="Roblox Creator Hub \"Free camera mode\""),
    dict(type="change", name="PERO OJO", label="¿QUIÉN LA PUEDE USAR?", before="TODOS", after="DUEÑO O EDITOR", up=False,
         note="o vos mismo en Studio, al probar", source="Roblox Creator Hub", dur=4.4),
    dict(type="list", title="LOS CONTROLES", items=["W A S D: VOLAR", "E / Q: SUBIR Y BAJAR", "RUEDA: ZOOM", "SHIFT: MÁS LENTO"],
         icons=["star", "up", "question", "clock"], step=0.6, dur=5.0, source="Roblox Creator Hub"),
    dict(type="hook", kicker="EXTRA", lines=[("CTRL+SHIFT+G", "y"), ("ESCONDE", "w"), ("LA INTERFAZ", "w")],
         sizes=(140, 140, 130), icon="check", dur=4.0, source="Roblox Creator Hub"),
    dict(type="question", q=["¿QUÉ", "GRABARÍAS?"], options=["MI JUEGO", "UN TRÁILER"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="la-camara-secreta", audio="musica")
if __name__ == "__main__": main(ep)
