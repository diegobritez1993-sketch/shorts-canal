"""Duo Bloxyy · 2026-12-13 14:00 · Secretos · VOZ IA + MÚSICA
Fuente: Roblox DevForum (10/8/2023) "Using keyboard shortcuts to reset your character...": el atajo es
"Esc > R > Enter" (Windows); el menú de Roblox (Esc) tiene el botón para reiniciar el personaje.
Roblox DevForum "Is there anyway I can disable respawning?" y otros: los creadores pueden desactivar el reinicio
en su juego (ResetButtonCallback)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE ROBLOX", lines=[("¿TE TRABASTE?", "w"), ("REINICIÁ EN", "w"), ("1 SEGUNDO", "y")],
         sizes=(130, 130, 170), icon="lock", dur=3.6,
         vo="¿Te quedaste trabado? Reiniciá en un segundo."),
    dict(type="list", title="EN LA COMPU", items=["1. APRETÁ ESC", "2. APRETÁ R", "3. APRETÁ ENTER"],
         icons=["star", "star", "check"], step=0.7, dur=4.6, source="Roblox DevForum, 10/8/2023",
         vo="En la compu: apretá escape, después erre, y después enter."),
    dict(type="hook", kicker="¿QUÉ PASA?", lines=[("TU AVATAR", "w"), ("REAPARECE", "y"), ("EN EL INICIO", "w")],
         sizes=(130, 160, 120), icon="cube", dur=4.0,
         vo="Tu avatar se reinicia y aparece de nuevo en el punto de inicio."),
    dict(type="versus", title="¿CUÁL ES MÁS RÁPIDO?", left=("CON EL MOUSE", "LENTO"), right=("ESC R ENTER", "¡YA!"),
         dur=4.2, vo="Es mucho más rápido que buscar el botón con el mouse."),
    dict(type="alert", lines=[("OJO:", "w"), ("NO SIEMPRE", "r")], sizes=(110, 150),
         sub="ALGUNOS JUEGOS LO DESACTIVAN", source="Roblox DevForum", dur=4.0,
         vo="Ojo: algunos juegos desactivan el reinicio a propósito."),
    dict(type="question", q=["¿LO", "SABÍAS?"], options=["SÍ, LO USO", "NO, RECIÉN"], dur=4.0,
         vo="¿Vos ya lo sabías? Comentá."),
    dict(type="outro", dur=3.0),
], title="reinicia-en-un-segundo", audio="musica")
if __name__ == "__main__": main(ep)
