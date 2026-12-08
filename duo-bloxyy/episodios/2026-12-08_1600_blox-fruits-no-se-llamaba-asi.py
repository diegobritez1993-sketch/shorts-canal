"""Duo Bloxyy · 2026-12-08 16:00 · Historia · VOZ IA + ASMR
Fuentes: Roblox Wiki (Fandom) "Gamer Robot Inc/Blox Fruits": creado en enero de 2019 por mygame43 y rip_indra (Gamer Robot
Inc.); inspirado en One Piece; antes se llamaba "Blox Piece" y se renombró para evitar problemas de copyright.
Blox Fruits Wiki "Updates/9": Update 9, 25/12/2019, "mostly focused on renaming islands and Blox Fruits" (para que se
parezca menos a One Piece). OpenCritic (2025): "over 50 billion visits"."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("BLOX FRUITS", "y"), ("NO SE LLAMABA", "w"), ("ASÍ", "r")],
         sizes=(170, 130, 200), icon="question", dur=3.6,
         vo="Blox Frúts no siempre se llamó así."),
    dict(type="hook", kicker="ENERO DE 2019", lines=[("SE LLAMABA", "w"), ("BLOX PIECE", "y")], sizes=(150, 180),
         icon="star", dur=4.0, source="Roblox Wiki (Fandom)",
         vo="Salió en enero de dos mil diecinueve, con el nombre Blox Pís."),
    dict(type="list", title="¿QUÉ PASÓ?", items=["INSPIRADO EN ONE PIECE", "RIESGO DE COPYRIGHT", "NOMBRE NUEVO"],
         icons=["star", "alert", "check"], step=0.8, dur=4.8, source="Roblox Wiki (Fandom)",
         vo="Estaba inspirado en el animé Uan Pís, y para evitar problemas de derechos le cambiaron el nombre."),
    dict(type="hook", kicker="25/12/2019", lines=[("CAMBIARON", "w"), ("ISLAS", "y"), ("Y FRUTAS", "y")],
         sizes=(140, 170, 170), icon="gift", dur=4.0, source="Blox Fruits Wiki, Update 9",
         vo="En Navidad de ese año, una actualización renombró islas y frutas."),
    dict(type="stat", value=50000, suffix=" M", label="DE VISITAS", sub="más de 50 mil millones", source="OpenCritic, 2025",
         dur=4.2, vo="Hoy pasa las cincuenta mil millones de visitas."),
    dict(type="question", q=["¿CUÁL ES TU", "FRUTA FAVORITA?"], options=["DRAGON", "LEOPARD", "OTRA"], dur=4.2,
         vo="¿Cuál es tu fruta favorita? Comentá."),
    dict(type="outro", dur=3.0),
], title="blox-fruits-no-se-llamaba-asi", audio="asmr")
if __name__ == "__main__": main(ep)
