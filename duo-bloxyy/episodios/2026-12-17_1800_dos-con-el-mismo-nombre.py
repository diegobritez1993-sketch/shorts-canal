"""Duo Bloxyy · 2026-12-17 18:00 · Misterios (resueltos) · VOZ IA + MISTERIO
Fuente: Roblox DevForum "Say Hello to Display Names" (anuncio oficial, 9/2/2021): "Display Names are not unique";
"Usernames are globally unique names"; el usuario pasa a mostrarse con "@" adelante; pruebas desde el 14/4 y el 8/6/2021
"We have released the feature worldwide to 99% of users"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="MISTERIO DE ROBLOX", lines=[("DOS", "w"), ("CON EL MISMO", "w"), ("NOMBRE", "r")],
         sizes=(190, 120, 190), icon="ghost", dur=3.6,
         vo="Dos jugadores con el mismo nombre. ¿Cómo puede ser?"),
    dict(type="alert", lines=[("¿UN", "w"), ("IMPOSTOR?", "r")], sizes=(130, 160), sub="¿o un clon?", dur=3.4,
         vo="¿Es un impostor? ¿Un clon?"),
    dict(type="hook", kicker="LA VERDAD", lines=[("ES EL", "w"), ("NOMBRE", "y"), ("VISIBLE", "y")],
         sizes=(120, 190, 190), icon="chat", dur=4.6, source="Roblox DevForum, 9/2/2021",
         vo="La verdad: es el nombre visible, el Displei Neim. Ese se puede repetir."),
    dict(type="versus", title="¿CUÁL ES ÚNICO?", left=("NOMBRE VISIBLE", "SE REPITE"), right=("@USUARIO", "ÚNICO"),
         dur=4.6, source="Roblox DevForum (Display Names)",
         vo="El que tiene arroba es el usuario, y ese es único."),
    dict(type="hook", kicker="CONSEJO", lines=[("MIRÁ", "w"), ("SIEMPRE", "w"), ("EL @", "y")],
         sizes=(150, 150, 210), icon="lock", dur=4.4,
         vo="Consejo: para no caer con un impostor, mirá siempre el arroba."),
    dict(type="question", q=["¿TE CONFUNDISTE", "ALGUNA VEZ?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Te confundiste alguna vez? Comentá."),
    dict(type="outro", dur=3.0),
], title="dos-con-el-mismo-nombre", audio="misterio", mood="dark")
if __name__ == "__main__": main(ep)
