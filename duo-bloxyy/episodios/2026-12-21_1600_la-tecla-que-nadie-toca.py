"""Duo Bloxyy · 2026-12-21 16:00 · Secretos · SOLO TEXTO + ASMR
Fuentes: Roblox Creator Hub "Input" (create.roblox.com/docs/input): Tab = lista de jugadores; ` (acento grave) = mochila;
F11 = pantalla completa (Windows); F12 = graba video (Windows); \\ = activa/desactiva el modo de selección de interfaz.
Roblox DevForum "New Keybinds for Keyboard Navigation" 2/12/2022: la tecla \\ activa la selección de interfaz."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE ROBLOX", lines=[("LA TECLA", "w"), ("QUE NADIE", "w"), ("TOCA", "y")],
         sizes=(180, 160, 260), icon="lock", dur=3.4),
    dict(type="trivia", q=["¿QUÉ HACE LA", "TECLA  \\  ?"], options=["A) TE SACA DEL JUEGO", "B) BOTONES SIN MOUSE", "C) CAMBIA EL SERVIDOR"],
         answer=1, dur=7.0),
    dict(type="hook", kicker="DESDE 2022", lines=[("LA TOCÁS Y", "w"), ("ELEGÍS BOTONES", "y"), ("CON EL TECLADO", "w")],
         sizes=(130, 120, 120), icon="check", dur=4.0, source="Roblox DevForum, 2/12/2022"),
    dict(type="list", title="Y HAY MÁS", items=["TAB: LISTA DE JUGADORES", "F11: PANTALLA COMPLETA", "F12: GRABA VIDEO"],
         icons=["star", "up", "check"], dur=4.8, step=0.8, source="Roblox Creator Hub (Input) · F11 y F12 en Windows"),
    dict(type="alert", lines=[("¿SE TRABÓ", "w"), ("TU TECLADO?", "y")], sizes=(150, 140), sub="tocá  \\  otra vez y listo", dur=4.0,
         source="Roblox DevForum, 2/12/2022"),
    dict(type="outro", dur=3.0),
], title="la-tecla-que-nadie-toca", audio="asmr")
if __name__ == "__main__": main(ep)
