"""Duo Bloxyy · 2026-12-07 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: TechCrunch 2/9/2021 "Voice chat is coming to Roblox": voz espacial / por proximidad (los cercanos se escuchan
fuerte, los lejanos no); primero unos 5.000 desarrolladores de confianza de 13+. Roblox Newsroom 22/9/2021
"Introducing Age Verification": verificación opcional para 13+, en dos pasos: documento y selfie; da acceso anticipado
al chat de voz. Roblox Wiki (Fandom) "Voice chat": anunciado el 2/9/2021; lanzado el 8/11/2021 para todos los 13+."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA", lines=[("HASTA 2021", "y"), ("NADIE PODÍA", "w"), ("HABLAR", "r")],
         sizes=(150, 140, 180), icon="chat", dur=3.4,
         vo="Hasta dos mil veintiuno, en Roblox nadie podía hablar."),
    dict(type="hook", kicker="SEPTIEMBRE 2021", lines=[("LLEGA EL", "w"), ("CHAT DE VOZ", "g")], sizes=(150, 150),
         icon="chat", dur=4.0, source="TechCrunch, 2/9/2021",
         vo="En septiembre de dos mil veintiuno llegó el chat de voz."),
    dict(type="stat", title="PRIMERO LO PROBARON", value=5000, prefix="~", label="CREADORES", sub="todos de 13 años o más",
         source="TechCrunch, 2021", dur=3.6, vo="Primero lo probaron unos cinco mil creadores."),
    dict(type="hook", kicker="VOZ ESPACIAL", lines=[("ESCUCHÁS", "w"), ("A LOS QUE", "w"), ("ESTÁN CERCA", "y")],
         sizes=(150, 140, 140), icon="chat", dur=3.8, source="TechCrunch, 2021",
         vo="Era voz espacial: escuchás a los que están cerca."),
    dict(type="list", title="PARA USARLO", items=["13 AÑOS O MÁS", "FOTO DEL DOCUMENTO", "UNA SELFIE"],
         icons=["check", "lock", "check"], step=0.6, dur=4.6, source="Roblox Newsroom, 22/9/2021",
         vo="Había que tener trece y verificar con documento y selfie."),
    dict(type="hook", kicker="8 DE NOVIEMBRE 2021", lines=[("PARA TODOS", "w"), ("LOS DE 13+", "g")], sizes=(150, 160),
         icon="star", dur=3.8, source="Roblox Wiki (Fandom), Voice chat",
         vo="El ocho de noviembre llegó a todos los mayores de trece."),
    dict(type="question", q=["¿USÁS EL", "CHAT DE VOZ?"], options=["SÍ", "NO"], dur=3.8,
         vo="¿Y vos usás el chat de voz? Comentá."),
    dict(type="outro", dur=2.8),
], title="el-dia-que-roblox-empezo-a-hablar", audio="musica")
if __name__ == "__main__": main(ep)
