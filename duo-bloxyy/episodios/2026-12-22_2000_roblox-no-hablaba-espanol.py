"""Duo Bloxyy · 2026-12-22 20:00 · Historia · VOZ IA + MÚSICA
Fuentes: Roblox Corporate (corporate.roblox.com, 15/5/2018) "Roblox kicks off international expansion": el español
queda disponible junto al inglés en roblox.com; francés, alemán y portugués de Brasil "en los próximos meses"; más de
60 millones de usuarios activos por mes; moderación, soporte y recursos para padres en español; herramientas para que
los creadores publiquen juegos en varios idiomas. Roblox DevForum (16/8/2021) "Roblox Studio now in Spanish,
Portuguese, Japanese": Studio en español (File → Studio Settings → Language). Roblox salió al público en 2006."""
from _base import *
ep = Episode([
    dict(type="hook", kicker="HISTORIA DE ROBLOX", lines=[("ROBLOX NO", "w"), ("HABLABA", "w"), ("ESPAÑOL", "y")],
         sizes=(170, 170, 210), icon="chat", dur=3.6,
         vo="Roblox no siempre habló español."),
    dict(type="hook", kicker="DE 2006 A 2018", lines=[("SOLO EN", "w"), ("INGLÉS", "r")], sizes=(170, 230), icon="lock",
         dur=4.0, source="Roblox Corporate, 15/5/2018",
         vo="Desde dos mil seis, estuvo casi doce años solo en inglés."),
    dict(type="change", name="15 DE MAYO DE 2018", label="EL PRIMER IDIOMA NUEVO", before="INGLÉS", after="+ ESPAÑOL", up=True,
         note="el primero, antes que el portugués", dur=4.6, source="Roblox Corporate, 15/5/2018",
         vo="En dos mil dieciocho llegó el español. Fue el primero."),
    dict(type="stat", value=60, prefix="+", suffix=" M", label="POR MES", sub="jugadores que tenía Roblox en 2018", dur=4.2,
         source="Roblox Corporate, 15/5/2018",
         vo="En ese momento ya tenía más de sesenta millones de jugadores por mes."),
    dict(type="hook", kicker="AGOSTO DE 2021", lines=[("STUDIO", "y"), ("TAMBIÉN EN", "w"), ("ESPAÑOL", "w")],
         sizes=(210, 140, 170), icon="cube", dur=4.0, source="Roblox DevForum, 16/8/2021",
         vo="Y en dos mil veintiuno, Roblox Studio también."),
    dict(type="question", q=["¿JUGÁS EN", "ESPAÑOL O INGLÉS?"], options=["ESPAÑOL", "INGLÉS"], dur=3.8,
         vo="¿Y vos, jugás en español o en inglés? Comentá."),
    dict(type="outro", dur=3.0),
], title="roblox-no-hablaba-espanol", audio="musica")
if __name__ == "__main__": main(ep)
