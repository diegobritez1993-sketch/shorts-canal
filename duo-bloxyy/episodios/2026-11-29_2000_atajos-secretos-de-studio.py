"""Duo Bloxyy · 2026-11-29 20:00 · Secretos (Roblox Studio) · SOLO TEXTO + ASMR
Fuente: Roblox Creator Hub, "Studio shortcuts" (create.roblox.com/docs/studio/shortcuts), atajos por defecto en Windows:
Ctrl+D duplicar; Ctrl+G agrupar en un Model; Ctrl+U desagrupar; F = Zoom To (enfoca la cámara en lo seleccionado);
F5 Play; F8 Run (simula sin tu avatar); Shift+F5 Stop; Ctrl+P Quick Open; Alt+P publicar en Roblox. En Mac: Cmd en vez de Ctrl."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE ROBLOX STUDIO", lines=[("TECLAS QUE", "w"), ("TE AHORRAN", "w"), ("HORAS", "y")],
         sizes=(130, 130, 190), icon="lock", dur=3.6),
    dict(type="list", title="PARA CONSTRUIR", items=["CTRL + D: DUPLICAR", "CTRL + G: AGRUPAR", "CTRL + U: DESAGRUPAR"],
         icons=["cube", "cube", "cube"], step=0.6, dur=4.8, source="Roblox Creator Hub"),
    dict(type="hook", kicker="¿TE PERDISTE EN EL MAPA?", lines=[("TOCÁ LA", "w"), ("F", "y"), ("Y LA CÁMARA VA", "w"), ("A LO QUE ELEGISTE", "w")],
         sizes=(120, 220, 96, 96), icon="star", dur=4.4, source="Roblox Creator Hub"),
    dict(type="versus", title="PARA PROBAR TU JUEGO", left=("CON AVATAR", "F5"), right=("SIN AVATAR", "F8"),
         source="Roblox Creator Hub", dur=4.6),
    dict(type="list", title="Y DE YAPA", items=["SHIFT + F5: PARAR", "CTRL + P: ABRIR RÁPIDO", "ALT + P: PUBLICAR"],
         icons=["check", "check", "star"], step=0.6, dur=4.8, source="Roblox Creator Hub"),
    dict(type="question", q=["¿YA CREASTE", "TU JUEGO?"], options=["SÍ", "TODAVÍA NO"], dur=4.2),
    dict(type="outro", dur=3.0),
], title="atajos-secretos-de-studio", audio="asmr")
if __name__ == "__main__": main(ep)
