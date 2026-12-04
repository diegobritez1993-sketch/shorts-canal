"""Duo Bloxyy · 2026-12-04 20:00 · Secretos · VOZ IA + MÚSICA
Fuentes: Roblox DevForum, anuncio "Introducing the Maximum Framerate setting" (30/5/2024): nueva opción en la configuración
del juego; valores Default (60 FPS), 60, 120, 144 y 240 FPS; al lanzarse, solo en Windows (Mac más adelante).
Dexerto (30/5/2024): entrar a un juego → abrir la configuración (menú) → "Maximum Frame Rate" → elegir el límite."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETOS DE ROBLOX", lines=[("ROBLOX TE", "w"), ("FRENA A", "w"), ("60 FPS", "r")],
         sizes=(150, 150, 200), icon="lock", dur=3.8,
         vo="¿Sabías que Roblox te frena a sesenta FPS?"),
    dict(type="change", name="FPS MÁXIMOS", label="EN PC (WINDOWS)", before="60", after="240", up=True,
         note="desde mayo de 2024", source="Roblox DevForum, 2024", dur=4.2,
         vo="Pero en la compu lo podés subir hasta doscientos cuarenta."),
    dict(type="list", title="CÓMO ACTIVARLO", items=["ENTRÁ A UN JUEGO", "ABRÍ CONFIGURACIÓN", "MAXIMUM FRAME RATE"],
         icons=["cube", "chat", "star"], step=0.8, dur=5.0, source="Dexerto, 2024",
         vo="Entrá a un juego, abrí el menú, configuración, y buscá Máximum Freim Reit."),
    dict(type="versus", title="ELEGÍ TU LÍMITE", left=("NORMAL", "60"), right=("A FONDO", "240"), dur=4.2,
         source="Roblox DevForum (también hay 120 y 144)", vo="Hay sesenta, ciento veinte, ciento cuarenta y cuatro, y doscientos cuarenta."),
    dict(type="hook", kicker="OJO", lines=[("SOLO SE NOTA", "w"), ("SI TU PANTALLA", "w"), ("LO AGUANTA", "y")],
         sizes=(120, 115, 150), icon="alert", dur=4.0,
         vo="Ojo: se nota solo si tu pantalla aguanta esos cuadros."),
    dict(type="question", q=["¿A CUÁNTOS", "FPS JUGÁS?"], options=["60", "144", "240"], dur=4.2,
         vo="¿A cuántos FPS jugás vos? Comentá."),
    dict(type="outro", dur=3.0),
], title="roblox-a-240-fps", audio="musica")
if __name__ == "__main__": main(ep)
