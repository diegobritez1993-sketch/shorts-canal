"""Duo Bloxyy · 2026-12-06 16:00 · Secretos · VOZ IA + ASMR
Fuentes: Roblox Help Center, art. 203314230 "In-experience Settings and Help": "Shift Lock Switch enables you to toggle
between camera modes by pressing the Shift key", en la sección Settings (menú del juego).
Sportskeeda "How to turn on shift lock in Roblox": menú (ícono arriba a la izquierda o ESC) → Shift Lock Switch → apretar
Shift; la cámara queda fija; útil en obbys y peleas con espada. Roblox Creator Hub (StarterPlayer.EnableMouseLockOption):
cada juego puede desactivar la opción."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="¿TE PASA?", lines=[("TU CÁMARA", "w"), ("SE VA PARA", "w"), ("CUALQUIER LADO", "r")],
         sizes=(150, 130, 120), icon="question", dur=3.4,
         vo="¿Tu cámara se va para cualquier lado cuando saltás?"),
    dict(type="hook", kicker="EL SECRETO", lines=[("SHIFT", "w"), ("LOCK", "g")], sizes=(200, 200), icon="lock", dur=3.0,
         vo="El secreto se llama Shift Lok."),
    dict(type="list", title="CÓMO ACTIVARLO", items=["MENÚ (ESC)", "CONFIGURACIÓN", "SHIFT LOCK SWITCH"],
         icons=["star", "cube", "check"], step=0.7, dur=4.6, source="Roblox Help Center",
         vo="Abrí el menú, andá a configuración y activá Shift Lok Suich."),
    dict(type="versus", title="APRETÁ SHIFT", left=("SIN", "LIBRE"), right=("CON", "FIJA"), dur=4.2,
         source="Roblox Help Center",
         vo="Después apretás Shift y la cámara queda fija."),
    dict(type="list", title="IDEAL PARA", items=["OBBYS", "PELEAS CON ESPADA"], icons=["cube", "trophy"], step=0.7,
         dur=4.0, source="Sportskeeda", vo="Sirve un montón en obbys y peleas con espada."),
    dict(type="hook", kicker="OJO", lines=[("ALGUNOS JUEGOS", "w"), ("LO DESACTIVAN", "r")], sizes=(120, 130),
         icon="alert", dur=3.2, source="Roblox Creator Hub", vo="Ojo: algunos juegos lo desactivan."),
    dict(type="question", q=["¿JUGÁS CON", "SHIFT LOCK?"], options=["SIEMPRE", "NUNCA"], dur=4.0,
         vo="¿Vos jugás con Shift Lok? Comentá."),
    dict(type="outro", dur=2.8),
], title="el-truco-de-la-camara", audio="asmr")
if __name__ == "__main__": main(ep)
