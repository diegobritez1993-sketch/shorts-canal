"""Duo Bloxyy · 2026-12-12 14:00 · Cosas que no sabías · SOLO TEXTO + MÚSICA
Fuentes: Roblox Newsroom (5/2/2024) "Roblox Introduces AI-Powered Real-Time Chat Translations in 16 Languages":
traducción automática e instantánea del chat de texto entre usuarios, con IA propia; ~1 de cada 3 mensajes del chat
dentro de los juegos necesitaba traducción. Roblox DevForum "In-Experience Text Chat Translations" (5/2/2024): 16 idiomas
(chino simpl./trad., inglés, alemán, francés, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español,
tailandés, turco, vietnamita); se puede alternar entre original y traducción y apagarlo en Configuración.
Engadget (feb. 2024): latencia de ~100 ms."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="COSAS QUE NO SABÍAS", lines=[("EL CHAT DE", "w"), ("ROBLOX", "y"), ("TE TRADUCE", "r")],
         sizes=(140, 180, 150), icon="chat", dur=3.6),
    dict(type="change", name="VOS ESCRIBÍS", label="EL OTRO LEE EN INGLÉS", before="HOLA", after="HELLO", up=True,
         note="al instante y automático", source="Roblox Newsroom, 5/2/2024", dur=4.2),
    dict(type="stat", title="FUNCIONA EN", value=16, label="IDIOMAS", sub="automático, desde febrero de 2024",
         source="Roblox DevForum, 5/2/2024", dur=4.0),
    dict(type="list", title="ALGUNOS", items=["ESPAÑOL", "PORTUGUÉS", "JAPONÉS", "COREANO"],
         icons=["check", "check", "check", "check"], step=0.7, dur=4.6, source="Roblox DevForum, 5/2/2024"),
    dict(type="hook", kicker="EN LOS JUEGOS", lines=[("1 DE CADA 3", "y"), ("MENSAJES", "w"), ("PIDE TRADUCCIÓN", "r")],
         sizes=(150, 140, 110), icon="question", dur=4.0, source="Roblox Newsroom, 5/2/2024"),
    dict(type="question", q=["¿YA TE TRADUJO", "UN MENSAJE?"], options=["SÍ", "NO"], dur=4.0),
    dict(type="outro", dur=3.0),
], title="el-chat-te-traduce", audio="musica")
if __name__ == "__main__": main(ep)
