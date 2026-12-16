"""Duo Bloxyy · 2026-12-16 16:00 · Secretos · VOZ IA + ASMR
Fuentes: Roblox DevForum "Free VIP Servers Now Available" (15/6/2020): los creadores pueden ofrecer servidores VIP gratis
(opción "Free"); cada jugador puede crear uno por juego; lista de hasta 50 personas o todos tus amigos.
Roblox Help Center "Private/VIP Servers FAQ": sección Servidores abajo en la página del juego → Servidores privados (si el
creador lo activó) → botón "Crear servidor privado" → nombre → configurar; permitir hasta 50 usuarios o la lista de amigos.
Roblox Creator Hub "Private servers": el creador los puede hacer gratis para todos (desactivando "Requires Robux")."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="SECRETO DE ROBLOX", lines=[("SERVIDOR", "w"), ("PRIVADO", "w"), ("GRATIS", "g")],
         sizes=(150, 150, 200), icon="lock", dur=3.8,
         vo="Hay juegos donde tu servidor privado es gratis."),
    dict(type="list", title="CÓMO SE HACE", items=["ENTRÁ AL JUEGO (PÁGINA)", "BAJÁ A «SERVIDORES»", "CREAR SERVIDOR PRIVADO"],
         icons=["check", "check", "star"], step=0.9, dur=5.2, source="Roblox Help Center (Private Servers FAQ)",
         vo="Entrá a la página del juego, bajá a servidores, y tocá crear servidor privado."),
    dict(type="stat", value=50, label="INVITADOS", sub="o toda tu lista de amigos", dur=4.0,
         source="Roblox Help Center",
         vo="Invitás hasta cincuenta personas, o a todos tus amigos."),
    dict(type="hook", kicker="DESDE JUNIO 2020", lines=[("SOLO SI", "w"), ("EL CREADOR", "w"), ("LO ACTIVÓ", "y")],
         sizes=(140, 140, 160), icon="question", dur=4.0, source="Roblox DevForum, 15/6/2020",
         vo="Ojo: solo si el creador lo activó. Si no, cuesta Robux."),
    dict(type="question", q=["¿CON QUIÉN", "JUGARÍAS?"], options=["AMIGOS", "FAMILIA"], dur=4.0,
         vo="¿Con quién jugarías? Comentá."),
    dict(type="outro", dur=3.0),
], title="servidor-privado-gratis", audio="asmr")
if __name__ == "__main__": main(ep)
