"""Duo Bloxyy · 2026-12-31 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuente: Roblox Creator Hub "Avatar Settings" (create.roblox.com/docs/studio/avatar-settings): ventana del menú File o
pestaña Avatar de Studio que cambia cómo se ven y se comportan los avatares en TODA la experiencia: tipo de avatar
(R6 Only, R15 Only, R15 y R6), escala del cuerpo (Player Choice o Custom Scale), límites de cuerpo, ropa (límites y
reemplazos por ID), accesorios (límites, reemplazos, efectos), paquetes de animación, colisión. Es una configuración
del juego, no de tu cuenta."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO", lines=[("¿POR QUÉ", "w"), ("TU AVATAR", "w"), ("CAMBIÓ?", "y")],
         sizes=(150, 150, 190), icon="question", dur=3.6,
         vo="¿Entraste a un juego y tu avatar cambió?"),
    dict(type="alert", lines=[("¿MÁS CHICO?", "w"), ("¿SIN ACCESORIOS?", "r")], sizes=(130, 110),
         sub="y afuera se ve normal", dur=3.8,
         vo="Más chico, sin accesorios... y afuera está normal."),
    dict(type="trivia", q=["¿QUIÉN", "LO CAMBIÓ?"], options=["A) UN HACKER", "B) EL CREADOR", "C) UN ERROR"],
         answer=1, dur=7.0, source="Roblox Creator Hub · Avatar Settings",
         vo="¿Quién lo cambió? ¿Un hacker, el creador del juego, o un error?"),
    dict(type="list", title="LO QUE PUEDE CAMBIAR", items=["R6 O R15", "TU TAMAÑO", "ROPA Y ACCESORIOS"],
         icons=["cube", "up", "star"], step=0.9, dur=4.6, source="Roblox Creator Hub · Avatar Settings",
         vo="El creador elige erre seis o erre quince, el tamaño, la ropa y los accesorios."),
    dict(type="hook", kicker="LA VERDAD", lines=[("TU CUENTA", "w"), ("NO CAMBIA", "y")],
         sizes=(150, 180), icon="check", dur=3.8, source="Roblox Creator Hub · Avatar Settings",
         vo="Tranqui: tu cuenta no cambia. Es solo en ese juego."),
    dict(type="question", q=["¿TE PASÓ", "ALGUNA VEZ?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Te pasó alguna vez? Contalo en los comentarios."),
    dict(type="outro", dur=3.0),
], title="tu-avatar-cambio-solo", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
