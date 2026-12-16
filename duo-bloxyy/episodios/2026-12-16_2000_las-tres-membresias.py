"""Duo Bloxyy · 2026-12-16 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox Wiki (Fandom) "Builders Club": lanzado el 16/8/2007, primera membresía de Roblox.
Roblox DevForum "Roblox Premium is here!" (23/9/2019): Premium reemplaza a Builders Club (BC → Premium 450, TBC → 1000,
OBC → 2200). Roblox Newsroom "Introducing Roblox Plus" (anunciado 10/4/2026, lanzamiento 30/4/2026): US$ 4,99 por mes;
10% de descuento (20% desde el 3er mes seguido), servidores privados gratis en juegos compatibles, mandar Robux sin comisión,
insignia en el perfil; Premium deja de aceptar nuevas suscripciones."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ROBLOX TUVO", "w"), ("3 MEMBRESÍAS", "y")],
         sizes=(140, 160), icon="trophy", dur=3.6,
         vo="Roblox tuvo tres membresías distintas."),
    dict(type="hook", kicker="AGOSTO 2007", lines=[("LA PRIMERA:", "w"), ("BUILDERS", "y"), ("CLUB", "y")],
         sizes=(130, 180, 180), icon="cube", dur=3.8, source="Roblox Wiki (Fandom)",
         vo="La primera, en dos mil siete: Bílders Clab."),
    dict(type="change", name="SE CAMBIÓ", label="SEPTIEMBRE 2019", before="BUILDERS CLUB", after="PREMIUM", up=True,
         note="450, 1.000 o 2.200 Robux por mes", source="Roblox DevForum, 23/9/2019", dur=4.4,
         vo="En dos mil diecinueve la cambiaron por Prémium."),
    dict(type="hook", kicker="ABRIL 2026", lines=[("LLEGÓ", "w"), ("ROBLOX PLUS", "g")], sizes=(150, 170),
         icon="star", dur=4.0, source="Roblox Newsroom, 10/4/2026",
         vo="Y en abril de este año llegó Roblox Plas."),
    dict(type="list", title="QUÉ TRAE PLUS", items=["DESCUENTO 10% (LUEGO 20%)", "MANDAR ROBUX", "INSIGNIA EN EL PERFIL"],
         icons=["star", "gift", "check"], step=0.9, dur=5.0, source="Roblox Newsroom (Roblox Plus)",
         vo="Trae descuentos, mandar Robux a otros, y una insignia. Prémium ya no acepta nuevos."),
    dict(type="question", q=["¿CUÁL", "TENÉS VOS?"], options=["PREMIUM", "PLUS", "NINGUNA"], dur=4.2,
         vo="¿Y vos cuál tenés? Comentá."),
    dict(type="outro", dur=3.0),
], title="las-tres-membresias", audio="musica")
if __name__ == "__main__": main(ep)
