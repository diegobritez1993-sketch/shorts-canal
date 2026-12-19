"""Duo Bloxyy · 2026-12-19 14:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox Investor Relations, comunicado del 15/4/2016 "ROBLOX ... Launching Cross-Platform on Oculus Rift":
llega a Oculus Rift, ~20 M de visitantes por mes ("la experiencia social VR más grande"), primera o tercera persona,
aceleraciones de salto y caída reducidas para la comodidad, juega con celulares, compus y consolas.
80.lv (7/8/2023): la beta abierta en Meta Quest salió el 27/7/2023; David Baszucki: "well over one million downloads
in the first 5 days". UploadVR: lanzamiento completo en la Quest Store el 27/9/2023 (Meta Connect)."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ROBLOX", "w"), ("EN REALIDAD", "w"), ("VIRTUAL", "y")],
         sizes=(180, 130, 190), icon="cube", dur=3.6,
         vo="¿Sabías que Roblox se juega en realidad virtual?"),
    dict(type="hook", kicker="15 DE ABRIL DE 2016", lines=[("LLEGÓ A", "w"), ("OCULUS RIFT", "y")],
         sizes=(150, 150), icon="star", dur=4.4, source="Roblox (comunicado), 15/4/2016",
         vo="En abril de dos mil dieciséis llegó a los lentes Oculus Rift."),
    dict(type="list", title="PARA NO MAREARTE", items=["PRIMERA PERSONA", "TERCERA PERSONA", "SALTOS MÁS SUAVES"],
         icon="check", dur=4.6, source="Roblox (comunicado), 15/4/2016",
         vo="Para no marearte: primera o tercera persona, y saltos más suaves."),
    dict(type="hook", kicker="27 DE JULIO DE 2023", lines=[("LLEGÓ A", "w"), ("META QUEST", "y")],
         sizes=(150, 160), icon="trophy", dur=4.0, source="80.lv, 7/8/2023",
         vo="Y en dos mil veintitrés llegó a los Meta Quest."),
    dict(type="stat", value=1, prefix="+", suffix=" MILLÓN", label="DE DESCARGAS", sub="en sus primeros 5 días",
         dur=4.2, source="80.lv (David Baszucki), 7/8/2023",
         vo="¡En cinco días pasó el millón de descargas!"),
    dict(type="question", q=["¿LO JUGARÍAS", "EN VR?"], options=["SÍ", "NO"], dur=3.6,
         vo="¿Vos lo jugarías en realidad virtual? Comentá."),
    dict(type="outro", dur=3.0),
], title="roblox-en-realidad-virtual", audio="musica")
if __name__ == "__main__": main(ep)
