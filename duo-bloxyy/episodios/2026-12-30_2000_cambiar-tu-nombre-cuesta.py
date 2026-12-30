"""Duo Bloxyy · 2026-12-30 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox Wiki (Fandom) "Timeline of Roblox history/2013": 22/10/2013 "Users can change usernames for 1000 Robux".
Roblox Help Center art. 203313130 "How to change your username": cada cambio de usuario cuesta Robux (el nombre visible
es gratis); los nombres anteriores se ven en Configuración, el perfil y la búsqueda de personas; se conserva la fecha de
creación de la cuenta. Game Rant vía OpenCritic (2/8/2024): la cuenta @coo7kiie cambió su nombre 769 veces, a 1.000 Robux
cada cambio (~769.000 Robux)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("CAMBIAR", "w"), ("TU NOMBRE", "y"), ("NO SE PODÍA", "w")],
         sizes=(150, 180, 140), icon="lock", dur=3.6,
         vo="Antes, en Roblox no podías cambiar tu nombre."),
    dict(type="hook", kicker="22 DE OCTUBRE", lines=[("DE 2013", "y"), ("SE HABILITÓ", "w")],
         sizes=(190, 140), icon="clock", dur=3.8, source="Roblox Wiki (Fandom) · Timeline 2013",
         vo="Recién el veintidós de octubre de dos mil trece se pudo."),
    dict(type="stat", value=1000, suffix=" R$", label="CADA CAMBIO", sub="el nombre visible es gratis", dur=4.2,
         source="Roblox Wiki · Timeline 2013 / Roblox Help Center",
         vo="Pero cuesta mil Robux. El nombre visible es gratis."),
    dict(type="alert", lines=[("TUS NOMBRES", "w"), ("VIEJOS SE VEN", "y")], sizes=(130, 130),
         sub="en tu perfil y en la búsqueda", dur=4.2, source="Roblox Help Center · Change username",
         vo="Ojo: tus nombres viejos los puede ver cualquiera."),
    dict(type="stat", value=769, label="CAMBIOS DE NOMBRE", sub="una sola cuenta · ¡769.000 Robux!", dur=4.4,
         source="Game Rant / OpenCritic, 2/8/2024",
         vo="Un jugador se cambió el nombre setecientas sesenta y nueve veces."),
    dict(type="question", q=["¿TE CAMBIASTE", "EL NOMBRE?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Y vos, te lo cambiaste alguna vez? Comentá."),
    dict(type="outro", dur=3.0),
], title="cambiar-tu-nombre-cuesta", audio="musica")
if __name__ == "__main__": main(ep)
